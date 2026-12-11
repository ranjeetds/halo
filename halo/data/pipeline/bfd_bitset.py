"""Exact single-table BFD/truncate prototype for non-null integer Arrow lists.

The TRL packer remains the caller's fallback. This module makes no changes to
Halo or the official benchmark kit.
"""

from collections import defaultdict, deque
from collections.abc import Sequence

import numpy as np
import pyarrow as pa


def best_fit_bins(lengths: Sequence[int], capacity: int) -> list[list[int]]:
    """Return source row indices in TRL bin creation and insertion order."""
    if not 1 <= capacity <= 32768:
        raise ValueError("capacity outside the bounded bitset path")
    if any(length < 0 or length > capacity for length in lengths):
        raise ValueError("length outside bin capacity")
    available = 1 << capacity  # A fresh bin is always an option.
    queues: dict[int, deque[int]] = defaultdict(deque)
    bins: list[list[int]] = []
    for row in sorted(range(len(lengths)), key=lengths.__getitem__, reverse=True):
        length = lengths[row]
        if not length:
            break
        suffix = available >> length
        lowest = suffix & -suffix
        space = length + lowest.bit_length() - 1
        if space == capacity:
            index = len(bins)
            bins.append([])
        else:
            queue = queues[space]
            index = queue.popleft()
            if not queue:
                available ^= 1 << space
        bins[index].append(row)
        rest = space - length
        if rest:
            queues[rest].append(index)
            available |= 1 << rest
    return bins


def starts_type(arrow_type):
    return pa.int64() if pa.types.is_large_list(arrow_type) else pa.int32()


def pack_integer_table(table: pa.Table, capacity: int) -> pa.Table | None:
    """Return exact BFD/truncate output or signal that stock must handle it."""
    if not 1 <= capacity <= 32768 or not table.num_rows or not table.num_columns:
        return None
    if "seq_lengths" in table.column_names:
        return None
    columns = []
    first_lengths = None
    for column in table.columns:
        arrow_type = column.type
        if not (pa.types.is_list(arrow_type) or pa.types.is_large_list(arrow_type)):
            return None
        if column.null_count or arrow_type.value_type != pa.int32():
            return None
        chunks = []
        lengths_by_chunk = []
        for array in column.chunks:
            if array.values.null_count:
                return None
            offsets = array.offsets.to_numpy()
            chunks.append((array.values, offsets))
            lengths_by_chunk.append(np.diff(offsets))
        lengths = lengths_by_chunk[0] if len(chunks) == 1 else np.concatenate(lengths_by_chunk)
        if first_lengths is None:
            first_lengths = lengths
            offset_type = starts_type(arrow_type)
        elif starts_type(arrow_type) != offset_type or not np.array_equal(first_lengths, lengths):
            return None
        columns.append((arrow_type, chunks))
    lengths = np.minimum(first_lengths, capacity).tolist()
    bins = best_fit_bins(lengths, capacity)
    if not bins:
        return None

    row_order = [row for members in bins for row in members]
    doc_lengths = np.asarray([lengths[row] for row in row_order], dtype=np.int32)
    bin_sizes = np.asarray([len(members) for members in bins], dtype=np.int64)
    doc_boundaries = np.concatenate(([0], np.cumsum(bin_sizes)))
    doc_ends = np.concatenate(([0], np.cumsum(doc_lengths, dtype=np.int64)))
    bin_offsets = doc_ends[doc_boundaries]
    if offset_type == pa.int32() and bin_offsets[-1] > np.iinfo(np.int32).max:
        return None

    output = []
    for arrow_type, chunks in columns:
        if len(chunks) == 1:
            source, offsets = chunks[0]
            fragments = [source.slice(int(offsets[row]), lengths[row]) for row in row_order]
        else:
            chunk_starts = np.concatenate(([0], np.cumsum([len(off) - 1 for _, off in chunks])))
            locations = np.searchsorted(chunk_starts[1:], row_order, side="right").tolist()
            chunk_starts = chunk_starts.tolist()
            fragments = []
            for row, location in zip(row_order, locations, strict=True):
                source, offsets = chunks[location]
                fragments.append(source.slice(int(offsets[row - chunk_starts[location]]), lengths[row]))
        values = pa.concat_arrays(fragments)
        packed_offsets = pa.array(bin_offsets, type=offset_type)
        array_type = pa.LargeListArray if pa.types.is_large_list(arrow_type) else pa.ListArray
        output.append(array_type.from_arrays(packed_offsets, values))
    if doc_boundaries[-1] > np.iinfo(np.int32).max:
        return None
    output.append(pa.ListArray.from_arrays(pa.array(doc_boundaries, type=pa.int32()), pa.array(doc_lengths, type=offset_type)))
    return pa.Table.from_arrays(output, names=table.column_names + ["seq_lengths"])
