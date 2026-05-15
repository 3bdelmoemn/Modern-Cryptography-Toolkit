import hashlib
import os
import time
from functools import wraps
from typing import Callable, Tuple


def sha256_hash(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def verify_integrity(original: bytes, decrypted: bytes) -> bool:
    return sha256_hash(original) == sha256_hash(decrypted)


def random_bytes(n: int) -> bytes:
    return os.urandom(n)


def benchmark(func: Callable, *args, **kwargs) -> Tuple[any, float]:
    start = time.perf_counter()
    result = func(*args, **kwargs)
    elapsed = (time.perf_counter() - start) * 1000  # ms
    return result, elapsed


def pad_to_block(data: bytes, block_size: int) -> bytes:
    """PKCS7 padding"""
    pad_len = block_size - (len(data) % block_size)
    return data + bytes([pad_len] * pad_len)


def unpad_from_block(data: bytes) -> bytes:
    """Remove PKCS7 padding"""
    pad_len = data[-1]
    return data[:-pad_len]
