from pydantic import BaseModel
from typing import Optional


class EncryptResponse(BaseModel):
    ciphertext_b64: str
    key_b64: Optional[str] = None
    iv_b64: str
    sha256: str
    size_bytes: int
    algorithm: str


class DecryptResponse(BaseModel):
    plaintext_b64: str
    sha256: str
    size_bytes: int
    algorithm: str
    verified: bool


class RSAKeyPair(BaseModel):
    public_key_pem: str
    private_key_pem: str
    key_size: int


class HybridEncryptResponse(BaseModel):
    ciphertext_b64: str
    encrypted_aes_key_b64: str
    iv_b64: str
    sha256: str
    size_bytes: int


class HybridDecryptResponse(BaseModel):
    plaintext_b64: str
    sha256: str
    size_bytes: int
    verified: bool


class HashResponse(BaseModel):
    sha256: str
    size_bytes: int


class BenchmarkResult(BaseModel):
    algorithm: str
    operation: str
    data_size_bytes: int
    time_ms: float
    throughput_mbps: float


class BenchmarkResponse(BaseModel):
    results: list[BenchmarkResult]
    aes_encrypt_ms: float
    des_encrypt_ms: float
    aes_decrypt_ms: float
    des_decrypt_ms: float
    winner: str
