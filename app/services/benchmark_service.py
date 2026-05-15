import time
from app.services.aes_service import aes_encrypt, aes_decrypt
from app.services.des_service import des_encrypt, des_decrypt
from app.utils.crypto_utils import random_bytes


def _timed(func, *args, **kwargs):
    start = time.perf_counter()
    result = func(*args, **kwargs)
    return result, (time.perf_counter() - start) * 1000


def run_benchmark(data_size_kb: int = 64) -> dict:
    data = random_bytes(data_size_kb * 1024)
    size_bytes = len(data)
    throughput = lambda ms: round((size_bytes / 1024 / 1024) / (ms / 1000), 2)

    aes_enc_result, aes_enc_ms = _timed(aes_encrypt, data)
    aes_dec_result, aes_dec_ms = _timed(
        aes_decrypt,
        aes_enc_result["ciphertext"],
        aes_enc_result["key"],
        aes_enc_result["iv"],
    )

    des_enc_result, des_enc_ms = _timed(des_encrypt, data)
    des_dec_result, des_dec_ms = _timed(
        des_decrypt,
        des_enc_result["ciphertext"],
        des_enc_result["key"],
        des_enc_result["iv"],
    )

    results = [
        {
            "algorithm": "AES-256",
            "operation": "encrypt",
            "data_size_bytes": size_bytes,
            "time_ms": round(aes_enc_ms, 3),
            "throughput_mbps": throughput(aes_enc_ms),
        },
        {
            "algorithm": "AES-256",
            "operation": "decrypt",
            "data_size_bytes": size_bytes,
            "time_ms": round(aes_dec_ms, 3),
            "throughput_mbps": throughput(aes_dec_ms),
        },
        {
            "algorithm": "DES",
            "operation": "encrypt",
            "data_size_bytes": size_bytes,
            "time_ms": round(des_enc_ms, 3),
            "throughput_mbps": throughput(des_enc_ms),
        },
        {
            "algorithm": "DES",
            "operation": "decrypt",
            "data_size_bytes": size_bytes,
            "time_ms": round(des_dec_ms, 3),
            "throughput_mbps": throughput(des_dec_ms),
        },
    ]

    winner = "AES-256" if aes_enc_ms < des_enc_ms else "DES"

    return {
        "results": results,
        "aes_encrypt_ms": round(aes_enc_ms, 3),
        "des_encrypt_ms": round(des_enc_ms, 3),
        "aes_decrypt_ms": round(aes_dec_ms, 3),
        "des_decrypt_ms": round(des_dec_ms, 3),
        "winner": winner,
        "data_size_kb": data_size_kb,
    }
