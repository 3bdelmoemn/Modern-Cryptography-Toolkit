from fastapi import APIRouter, UploadFile, File, Form, HTTPException
import base64

from app.services.des_service import des_encrypt, des_decrypt
from app.models.schemas import EncryptResponse, DecryptResponse

router = APIRouter(prefix="/des", tags=["DES"])


@router.post("/encrypt", response_model=EncryptResponse)
async def encrypt_file(file: UploadFile = File(...)):
    data = await file.read()
    result = des_encrypt(data)
    return EncryptResponse(
        ciphertext_b64=base64.b64encode(result["ciphertext"]).decode(),
        iv_b64=base64.b64encode(result["iv"]).decode(),
        sha256=result["sha256"],
        size_bytes=len(result["ciphertext"]),
        algorithm="DES-CBC",
        key_b64=base64.b64encode(result["key"]).decode(),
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
        result = des_decrypt(ciphertext, key, iv)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Decryption failed: {str(e)}")

    verified = (original_sha256 == result["sha256"]) if original_sha256 else False
    return DecryptResponse(
        plaintext_b64=base64.b64encode(result["plaintext"]).decode(),
        sha256=result["sha256"],
        size_bytes=len(result["plaintext"]),
        algorithm="DES-CBC",
        verified=verified,
    )
