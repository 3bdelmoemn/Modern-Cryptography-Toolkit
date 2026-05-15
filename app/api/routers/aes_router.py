from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from fastapi.responses import Response
import base64

from app.services.aes_service import aes_encrypt, aes_decrypt
from app.models.schemas import EncryptResponse, DecryptResponse

router = APIRouter(prefix="/aes", tags=["AES"])


@router.post("/encrypt", response_model=EncryptResponse)
async def encrypt_file(file: UploadFile = File(...)):
    data = await file.read()
    result = aes_encrypt(data)
    return EncryptResponse(
        ciphertext_b64=base64.b64encode(result["ciphertext"]).decode(),
        key_b64=base64.b64encode(result["key"]).decode(),
        iv_b64=base64.b64encode(result["iv"]).decode(),
        sha256=result["sha256"],
        size_bytes=len(result["ciphertext"]),
        algorithm="AES-256-CBC",
    )


@router.post("/decrypt", response_model=DecryptResponse)
async def decrypt_file(
    ciphertext_b64: str = Form(...),
    key_b64: str = Form(...),
    iv_b64: str = Form(...),
    original_sha256: str = Form(None),
):
    try:
        ciphertext = base64.b64decode(ciphertext_b64)
        key = base64.b64decode(key_b64)
        iv = base64.b64decode(iv_b64)
        result = aes_decrypt(ciphertext, key, iv)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Decryption failed: {str(e)}")

    verified = (original_sha256 == result["sha256"]) if original_sha256 else False
    return DecryptResponse(
        plaintext_b64=base64.b64encode(result["plaintext"]).decode(),
        sha256=result["sha256"],
        size_bytes=len(result["plaintext"]),
        algorithm="AES-256-CBC",
        verified=verified,
    )


@router.post("/encrypt-with-key", response_model=EncryptResponse)
async def encrypt_with_key(
    file: UploadFile = File(...),
    key_b64: str = Form(...),
):
    try:
        data = await file.read()
        key = base64.b64decode(key_b64)
        if len(key) != 32:
            raise HTTPException(status_code=400, detail="AES key must be 32 bytes (256-bit)")
        result = aes_encrypt(data, key)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    return EncryptResponse(
        ciphertext_b64=base64.b64encode(result["ciphertext"]).decode(),
        iv_b64=base64.b64encode(result["iv"]).decode(),
        sha256=result["sha256"],
        size_bytes=len(result["ciphertext"]),
        algorithm="AES-256-CBC",
    )
