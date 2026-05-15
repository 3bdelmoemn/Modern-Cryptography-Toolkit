from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad
from app.utils.crypto_utils import random_bytes, sha256_hash


DES_KEY_SIZE = 8   # 64-bit (56 effective)
DES_BLOCK_SIZE = 8


def generate_des_key() -> bytes:
    return random_bytes(DES_KEY_SIZE)


def des_encrypt(data: bytes, key: bytes | None = None) -> dict:
    if key is None:
        key = generate_des_key()
    iv = random_bytes(DES_BLOCK_SIZE)
    cipher = DES.new(key, DES.MODE_CBC, iv)
    ciphertext = cipher.encrypt(pad(data, DES_BLOCK_SIZE))
    return {
        "ciphertext": ciphertext,
        "iv": iv,
        "key": key,
        "sha256": sha256_hash(data),
    }


def des_decrypt(ciphertext: bytes, key: bytes, iv: bytes) -> dict:
    cipher = DES.new(key, DES.MODE_CBC, iv)
    plaintext = unpad(cipher.decrypt(ciphertext), DES_BLOCK_SIZE)
    return {
        "plaintext": plaintext,
        "sha256": sha256_hash(plaintext),
    }
