"""Opt-in GENESIS X research boundary for exact raw-text tokenization.

Only the stock fast-tokenizer wrapper and ordinary Arrow UTF-8 are eligible.
The native library is built from the pinned, attributed Tokenizers research
source, outside the benchmark kit. Default behavior is unchanged.
"""

from __future__ import annotations

import ctypes as c
import dataclasses
import hashlib
import json
import logging
import os
from collections.abc import Callable
from functools import lru_cache
from pathlib import Path

import numpy as np
import pyarrow as pa
from tokenizers import Tokenizer
from tokenizers.models import BPE
from transformers.tokenization_utils_tokenizers import TokenizersBackend

from halo.data.pipeline.rejected_rows import is_valid_example

logger = logging.getLogger(__name__)

_POINTER = c.c_void_p
_SIZE = c.c_size_t
_WRAPPER_METHODS = (
    "__call__",
    "_encode_plus",
    "_get_padding_truncation_strategies",
    "_convert_encoding",
    "set_truncation_and_padding",
)
_ABI = 1


@dataclasses.dataclass(frozen=True)
class NativeTextPlan:
    mode: str
    library: str
    library_sha256: str
    backend: bytes
    split_special: bool
    eos: int | None
    cap: int | None
    use_ids_only: bool

    def cache_metadata(self) -> dict:
        return {
            "native_token_buffer_abi": _ABI,
            "native_token_buffer_mode": self.mode,
            "native_token_buffer_library_sha256": self.library_sha256,
            "native_token_buffer_backend_sha256": hashlib.sha256(self.backend).hexdigest(),
            "native_token_buffer_split_special": self.split_special,
            "native_token_buffer_eos": self.eos,
            "native_token_buffer_cap": self.cap,
            "native_token_buffer_ids_only": self.use_ids_only,
        }


def _stock_fast_wrapper(tokenizer) -> bool:
    return (
        type(tokenizer).__module__.startswith("transformers.")
        and type(getattr(tokenizer, "backend_tokenizer", None)) is Tokenizer
        and all(
            getattr(type(tokenizer), name, None) is getattr(TokenizersBackend, name)
            and name not in vars(tokenizer)
            for name in _WRAPPER_METHODS
        )
    )


def _supports_ids_only(backend: Tokenizer) -> bool:
    if type(backend.model) is not BPE or backend.model.dropout not in (None, 0, 0.0):
        return False
    if backend.post_processor is None:
        return True
    proc = json.loads(backend.post_processor.__getstate__())
    return proc.get("type") == "ByteLevel" or (
        proc.get("type") == "TemplateProcessing"
        and proc.get("single") in (
          [{"Sequence": {"id": "A", "type_id": 0}}],
          [{"SpecialToken":{"id":"<|begin_of_text|>","type_id":0}},{"Sequence":{"id":"A","type_id":0}}],
        )
    )


def native_text_plan(tokenizer, config, dataset) -> NativeTextPlan | None:
    mode = os.environ.get("HALO_X_TOKEN_BUFFER", "")
    if mode not in ("", "arena", "ids", "ids-copy", "auto"):
        raise ValueError("HALO_X_TOKEN_BUFFER must be arena, ids, ids-copy, auto or unset")
    if not mode or config.tokenizer_backend != "hf" or dataset.format["type"] is not None:
        return None
    if not _stock_fast_wrapper(tokenizer) or dataset.data.schema.field(config.text_field).type != pa.string():
        return None
    eos = tokenizer.eos_token_id if config.append_eos else None
    cap = None if config.pack_sequences else config.max_length - int(eos is not None)
    if any(value is not None and not 0 <= value <= 2**31 - 1 for value in (cap, eos)):
        return None
    backend = tokenizer.backend_tokenizer
    if mode == "auto":
        if not _supports_ids_only(backend):
            return None
        mode = "ids"
    path = Path(os.environ["HALO_X_TOKEN_BUFFER_LIB"]).resolve(strict=True)
    return NativeTextPlan(
        mode=mode,
        library=str(path),
        library_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        backend=backend.to_str().encode(),
        split_special=bool(getattr(tokenizer, "split_special_tokens", False)),
        eos=eos,
        cap=cap,
        use_ids_only=mode in ("ids", "ids-copy") and _supports_ids_only(backend),
    )


@lru_cache(maxsize=2)
def _load_library(path: str, expected_sha256: str):
    if hashlib.sha256(Path(path).read_bytes()).hexdigest() != expected_sha256:
        raise RuntimeError("Native tokenizer library changed during preparation")
    native = c.CDLL(path)
    signatures = {
        "genesis_token_buffer_abi": ([], c.c_uint32),
        "open_tokenizer_bytes": ([c.c_char_p, _SIZE, c.c_bool], _POINTER),
        "close_tokenizer": ([_POINTER], None),
        "tokenize": (
            [_POINTER, _POINTER, _SIZE, _POINTER, _SIZE, _POINTER, _SIZE, _SIZE, _SIZE,
             c.c_int32, c.c_int32, c.c_bool], _POINTER
        ),
        "offsets_ptr": ([_POINTER], _POINTER),
        "values_ptr": ([_POINTER], _POINTER),
        "value_count": ([_POINTER], _SIZE),
        "row_count": ([_POINTER], _SIZE),
        "free_output": ([_POINTER], None),
    }
    for name, (arguments, result) in signatures.items():
        function = getattr(native, name)
        function.argtypes = arguments
        function.restype = result
    if native.genesis_token_buffer_abi() != _ABI:
        raise RuntimeError("Unexpected native tokenizer ABI")
    return native


class _OutputOwner:
    def __init__(self, native, handle):
        self.native = native
        self.handle = handle

    def __del__(self):
        self.native.free_output(self.handle)


def _token_buffer(address: int, size: int, owner: _OutputOwner, copy: bool) -> pa.Buffer:
    source = pa.foreign_buffer(address, size, base=owner)
    if not copy:
        return source
    target = pa.allocate_buffer(size)
    memoryview(target).cast("B")[:] = memoryview(source).cast("B")
    return target


class _WorkerTokenizer:
    def __init__(self, plan: NativeTextPlan):
        self.native = _load_library(plan.library, plan.library_sha256)
        self.handle = self.native.open_tokenizer_bytes(plan.backend, len(plan.backend), plan.split_special)
        if not self.handle:
            raise ValueError("Unable to deserialize the exact stock tokenizer backend in the native library")
        logger.info("Native X token buffer active (mode=%s, ids_only=%s)", plan.mode, plan.use_ids_only)

    def __del__(self):
        if getattr(self, "handle", None):
            self.native.close_tokenizer(self.handle)

    def encode(self, text: pa.StringArray, plan: NativeTextPlan) -> pa.ListArray | None:
        valid, offsets, values = text.buffers()
        handle = self.native.tokenize(
            self.handle, offsets.address, offsets.size // 4, values.address, values.size,
            valid.address if valid is not None else None, valid.size if valid is not None else 0,
            text.offset, len(text), -1 if plan.cap is None else plan.cap, -1 if plan.eos is None else plan.eos,
            plan.use_ids_only,
        )
        if not handle:
            return None
        owner = _OutputOwner(self.native, handle)
        tokens = self.native.value_count(handle)
        rows = self.native.row_count(handle)
        copy_buffers = plan.mode == "ids-copy"
        ids = pa.Array.from_buffers(pa.int32(), tokens, [
            None, _token_buffer(self.native.values_ptr(handle), 4 * tokens, owner, copy_buffers)
        ])
        offsets = pa.Array.from_buffers(pa.int32(), rows + 1, [
            None, _token_buffer(self.native.offsets_ptr(handle), 4 * (rows + 1), owner, copy_buffers)
        ])
        return pa.ListArray.from_arrays(offsets, ids)


@lru_cache(maxsize=2)
def _worker_tokenizer(pid: int, plan: NativeTextPlan) -> _WorkerTokenizer:
    # Never reuse a C handle inherited from a different worker.
    return _WorkerTokenizer(plan)


def accepted_native_text_batch(
    batch: pa.Table, *, text_field: str, process: Callable, plan: NativeTextPlan
) -> pa.Table:
    column = batch[text_field]
    chunks = []
    worker = _worker_tokenizer(os.getpid(), plan)
    if column.type == pa.string():
        for text in column.chunks:
            ids = worker.encode(text, plan)
            if ids is None:
                break
            masks = pa.ListArray.from_arrays(ids.offsets, pa.array(np.ones(len(ids.values), dtype=np.int8)))
            chunks.append(pa.table({"input_ids": ids, "attention_mask": masks}))
        else:
            if chunks:
                return pa.concat_tables(chunks)
    # If Rust refused one chunk, run the *entire* batch through stock, preserving all row ordering and error behavior.
    input_ids, attention_masks = [], []
    for text in column.to_pylist():
        row = process({text_field: text})
        if is_valid_example(row):
            input_ids.append(row["input_ids"])
            attention_masks.append(row["attention_mask"])
    return pa.table({
        "input_ids": pa.array(input_ids, type=pa.list_(pa.int32())),
        "attention_mask": pa.array(attention_masks, type=pa.list_(pa.int8())),
    })
