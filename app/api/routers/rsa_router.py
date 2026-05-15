from fastapi import APIRouter, Form, HTTPException
import base64

from app.services.rsa_service import generate_rsa_keypair, rsa_encrypt, rsa_decrypt
from app.models.schemas import RSAKeyPair

router = APIRouter(prefix="/rsa", tags=["RSA"])


@router.post("/generate-keys", response_model=RSAKeyPair)
async def generate_keys(key_size: int = 2048):
    if key_size not in (1024, 2048, 4096):
        raise HTTPException(status_code=400, detail="Key size must be 1024, 2048, or 4096")
    result = generate_rsa_keypair(key_size)
    return RSAKeyPair(**result)


@router.post("/encrypt")
async def encrypt_data(
    data_b64: str = Form(...),
    public_key_pem: str = Form(...),
):
    try:
        data = base64.b64decode(data_b64)
        ciphertext = rsa_encrypt(data, public_key_pem)
        return {"ciphertext_b64": base64.b64encode(ciphertext).decode()}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/decrypt")
async def decrypt_data(
    ciphertext_b64: str = Form(...),
    private_key_pem: str = Form(...),
):
    try:
        ciphertext = base64.b64decode(ciphertext_b64)
        plaintext = rsa_decrypt(ciphertext, private_key_pem)
        return {"plaintext_b64": base64.b64encode(plaintext).decode()}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
