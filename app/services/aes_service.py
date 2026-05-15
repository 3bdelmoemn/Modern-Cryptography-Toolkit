from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from app.utils.crypto_utils import random_bytes, sha256_hash


AES_KEY_SIZE = 32  # 256-bit
AES_BLOCK_SIZE = 16


def generate_aes_key() -> bytes:
    return random_bytes(AES_KEY_SIZE)


def aes_encrypt(data: bytes, key: bytes | None = None) -> dict:
    if key is None:
        key = generate_aes_key()
    iv = random_bytes(AES_BLOCK_SIZE)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    ciphertext = cipher.encrypt(pad(data, AES_BLOCK_SIZE))
    return {
        "ciphertext": ciphertext,
        "iv": iv,
        "key": key,
        "sha256": sha256_hash(data),
    }


def aes_decrypt(ciphertext: bytes, key: bytes, iv: bytes) -> dict:
    cipher = AES.new(key, AES.MODE_CBC, iv)
    plaintext = unpad(cipher.decrypt(ciphertext), AES_BLOCK_SIZE)
    return {
        "plaintext": plaintext,
        "sha256": sha256_hash(plaintext),
    }
