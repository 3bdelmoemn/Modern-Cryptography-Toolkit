import os
import base64
from pathlib import Path

STORAGE_ROOT = Path(__file__).parent.parent.parent / "storage"
UPLOADS_DIR = STORAGE_ROOT / "uploads"
ENCRYPTED_DIR = STORAGE_ROOT / "encrypted"
DECRYPTED_DIR = STORAGE_ROOT / "decrypted"
KEYS_DIR = STORAGE_ROOT / "keys"

for d in [UPLOADS_DIR, ENCRYPTED_DIR, DECRYPTED_DIR, KEYS_DIR]:
    d.mkdir(parents=True, exist_ok=True)


def save_file(directory: Path, filename: str, data: bytes) -> Path:
    path = directory / filename
    path.write_bytes(data)
    return path


def load_file(path: Path) -> bytes:
    return path.read_bytes()


def to_base64(data: bytes) -> str:
    return base64.b64encode(data).decode()


def from_base64(data: str) -> bytes:
    return base64.b64decode(data.encode())


def get_file_size(data: bytes) -> int:
    return len(data)
