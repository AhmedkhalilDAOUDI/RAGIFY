"""Upload validation before any untrusted parser sees the bytes."""

from dataclasses import dataclass
import hashlib
from io import BytesIO
from pathlib import PurePosixPath
import struct
import zipfile
import zlib


class IngestionError(ValueError):
    """An upload error safe to display to the user."""


@dataclass(frozen=True)
class IngestionSettings:
    max_size_bytes: int = 25 * 1024 * 1024
    max_pages: int = 500
    max_docx_uncompressed_bytes: int = 100 * 1024 * 1024
    max_docx_members: int = 1000


_MIMES = {
    ".pdf": "application/pdf",
    ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    ".md": "text/markdown",
    ".txt": "text/plain",
}


def sanitize_filename(filename: str) -> str:
    name = PurePosixPath(filename.replace("\\", "/")).name
    name = "".join(c for c in name if ord(c) >= 32 and ord(c) != 127).strip()
    if name in ("", ".", ".."):
        raise IngestionError("A valid filename is required.")
    return name


def _check_docx_archive(data: bytes, settings: IngestionSettings) -> None:
    with zipfile.ZipFile(BytesIO(data)) as archive:
        members = archive.infolist()
        if "word/document.xml" not in {item.filename for item in members}:
            raise IngestionError("The file content does not match its DOCX extension.")
        if len(members) > settings.max_docx_members:
            raise IngestionError("The DOCX has too many archive members.")
        total = 0
        for item in members:
            if item.flag_bits & 1 or item.compress_type not in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED):
                raise IngestionError("The DOCX uses unsupported ZIP features.")
            offset = item.header_offset
            if data[offset:offset + 4] != b"PK\x03\x04":
                raise IngestionError("The DOCX archive is damaged.")
            name_length, extra_length = struct.unpack_from("<HH", data, offset + 26)
            start = offset + 30 + name_length + extra_length
            end = start + item.compress_size
            if end > len(data):
                raise IngestionError("The DOCX archive is damaged.")
            inflater = zlib.decompressobj(-15) if item.compress_type == zipfile.ZIP_DEFLATED else None
            actual = 0
            crc = 0
            for position in range(start, end, 64 * 1024):
                chunk = data[position:min(position + 64 * 1024, end)]
                output = inflater.decompress(chunk, settings.max_docx_uncompressed_bytes - total + 1) if inflater else chunk
                total += len(output)
                actual += len(output)
                crc = zlib.crc32(output, crc)
                if total > settings.max_docx_uncompressed_bytes:
                    raise IngestionError("The DOCX expands beyond the safety limit.")
            if inflater:
                output = inflater.flush(settings.max_docx_uncompressed_bytes - total + 1)
                total += len(output)
                actual += len(output)
                crc = zlib.crc32(output, crc)
                if total > settings.max_docx_uncompressed_bytes:
                    raise IngestionError("The DOCX expands beyond the safety limit.")
                if not inflater.eof or inflater.unused_data:
                    raise IngestionError("The DOCX archive is damaged.")
            if actual != item.file_size or crc != item.CRC:
                raise IngestionError("The DOCX archive is damaged.")


def validate(data: bytes, filename: str, settings: IngestionSettings) -> tuple[str, str, str]:
    if not isinstance(data, bytes) or not data:
        raise IngestionError("The file is empty.")
    if len(data) > settings.max_size_bytes:
        raise IngestionError("The file exceeds the size limit.")
    name = sanitize_filename(filename)
    suffix = PurePosixPath(name).suffix.lower()
    if suffix not in _MIMES:
        raise IngestionError("Unsupported file type. Use PDF, DOCX, Markdown, or TXT.")
    if suffix == ".pdf":
        if not data.startswith(b"%PDF-"):
            raise IngestionError("The file content does not match its PDF extension.")
    elif suffix == ".docx":
        try:
            _check_docx_archive(data, settings)
        except IngestionError:
            raise
        except (zipfile.BadZipFile, OSError, RuntimeError, ValueError, struct.error, zlib.error):
            raise IngestionError("The DOCX archive is damaged.") from None
    else:
        if data.startswith(b"%PDF-") or zipfile.is_zipfile(BytesIO(data)):
            raise IngestionError("The file content does not match its text extension.")
        try:
            data.decode("utf-8", errors="strict")
        except UnicodeDecodeError:
            raise IngestionError("Text files must be valid UTF-8.") from None
    return name, _MIMES[suffix], hashlib.sha256(data).hexdigest()
