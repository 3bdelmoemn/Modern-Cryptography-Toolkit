from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
from Crypto.Hash import SHA256
from app.utils.crypto_utils import sha256_hash


def generate_rsa_keypair(key_size: int = 2048) -> dict:
    key = RSA.generate(key_size)
    return {
        "private_key_pem": key.export_key().decode(),
        "public_key_pem": key.publickey().export_key().decode(),
        "key_size": key_size,
    }


def rsa_encrypt(data: bytes, public_key_pem: str) -> bytes:
    key = RSA.import_key(public_key_pem.encode())
    cipher = PKCS1_OAEP.new(key, hashAlgo=SHA256)
    return cipher.encrypt(data)


def rsa_decrypt(ciphertext: bytes, private_key_pem: str) -> bytes:
    key = RSA.import_key(private_key_pem.encode())
    cipher = PKCS1_OAEP.new(key, hashAlgo=SHA256)
    return cipher.decrypt(ciphertext)
