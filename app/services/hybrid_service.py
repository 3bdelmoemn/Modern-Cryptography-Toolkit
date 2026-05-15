from app.services.aes_service import aes_encrypt, aes_decrypt, generate_aes_key
from app.services.rsa_service import rsa_encrypt, rsa_decrypt, generate_rsa_keypair
from app.utils.crypto_utils import sha256_hash


def hybrid_encrypt(data: bytes, public_key_pem: str) -> dict:
    aes_result = aes_encrypt(data)
    encrypted_aes_key = rsa_encrypt(aes_result["key"], public_key_pem)
    return {
        "ciphertext": aes_result["ciphertext"],
        "encrypted_aes_key": encrypted_aes_key,
        "iv": aes_result["iv"],
        "sha256": aes_result["sha256"],
    }


def hybrid_decrypt(
    ciphertext: bytes,
    encrypted_aes_key: bytes,
    iv: bytes,
    private_key_pem: str,
) -> dict:
    aes_key = rsa_decrypt(encrypted_aes_key, private_key_pem)
    result = aes_decrypt(ciphertext, aes_key, iv)
    return {
        "plaintext": result["plaintext"],
        "sha256": result["sha256"],
    }
