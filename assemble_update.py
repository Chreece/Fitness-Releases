"""Validate the public updater parts by reconstructing the release APK."""
import gzip
import hashlib
import io
from pathlib import Path
import re
import struct
import zipfile


def assemble(manifest, prior, expected_base, target):
    if hashlib.file_digest(prior, "sha256").hexdigest() != expected_base:
        raise ValueError("Unexpected base APK")
    prior.seek(0)
    parts = manifest["parts"]
    if not 1 <= len(parts) <= 96:
        raise ValueError("Invalid part count")
    stream = io.BytesIO()
    for part in parts:
        key = part["blob"]
        if not re.fullmatch("[0-9a-f]{40}", key):
            raise ValueError("Invalid part name")
        path = Path("objects", key + ".bin")
        if not 0 < path.stat().st_size == part["size"] <= 4 * 1024**2:
            raise ValueError("Invalid part size")
        block = path.read_bytes()
        if hashlib.sha256(block).hexdigest() != part["sha256"]:
            raise ValueError("Invalid part digest")
        stream.write(block)
        if stream.tell() > 96 * 1024**2:
            raise ValueError("Update too large")
    stream.seek(0)
    remaining = manifest["size"]
    with zipfile.ZipFile(prior) as base, gzip.GzipFile(fileobj=stream) as src:
        if src.read(4) != b"FIT1":
            raise ValueError("Invalid update header")
        while word := src.read(4):
            length, = struct.unpack(">i", word)
            reader = src
            if -512 <= length < 0:
                name = src.read(-length).decode("utf-8")
                length, crc = struct.unpack(">iq", src.read(12))
                item = base.getinfo(name)
                if (item.file_size, item.CRC) != (length, crc):
                    raise ValueError("Wrong base member")
                reader = base.open(item)
            if not 0 < length <= remaining:
                raise ValueError("Invalid output length")
            remaining -= length
            while length:
                data = reader.read(min(length, 131072))
                if not data:
                    raise ValueError("Truncated update")
                target.write(data)
                length -= len(data)
            if reader is not src:
                reader.close()
    if remaining:
        raise ValueError("Incomplete APK")
