"""Local, scoped callback transport for large synchronous Datasets map tasks."""
from functools import partial
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory

from multiprocess.reduction import ForkingPickler

MINIMUM_BYTES=4*1024*1024


def load_payload(path, digest, length, cache_key):
    with Path(path).open("rb") as source:
        blob=source.read(length+1)
    if len(blob)!=length or hashlib.sha256(blob).hexdigest()!=digest:
        raise ValueError("map callback payload integrity failure")
    return ForkingPickler.loads(blob)


class FileBackedMapPayload:
    """Keep the exact callable serialization, replacing repeated task-pipe copies."""
    def __init__(self, callback, kwargs, cache_key):
        self.callback=partial(callback,**kwargs) if kwargs else callback
        self.cache_key=cache_key
        self._scope=None
        self._file=None
        self._blob=bytes(ForkingPickler.dumps(self.callback))
        if len(self._blob)>=MINIMUM_BYTES:
            self._scope=TemporaryDirectory(prefix="halo-map-callback-")
            self._file=Path(self._scope.name)/"callback.pickle"
            try:
                with self._file.open("xb") as stream:
                    stream.write(self._blob)
                self._digest=hashlib.sha256(self._blob).hexdigest()
                self._length=len(self._blob)
            except Exception:
                self._scope.cleanup()
                raise
            self._blob=None

    def __call__(self,*args,**kwargs):
        return self.callback(*args,**kwargs)

    def __reduce__(self):
        if self._file is None:
            return ForkingPickler.loads,(self._blob,)
        return load_payload,(str(self._file),self._digest,self._length,self.cache_key)

    def close(self):
        if self._scope is not None:
            self._scope.cleanup()
