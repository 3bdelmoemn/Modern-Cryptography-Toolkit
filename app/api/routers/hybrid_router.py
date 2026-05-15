from fastapi import APIRouter, UploadFile, File, Form, HTTPException
import base64

from app.services.hybrid_service import hybrid_encrypt, hybrid_decrypt
from app.models.schemas import HybridEncryptResponse, HybridDecryptResponse

router = APIRouter(prefix="/hybrid", tags=["Hybrid"])


@router.post("/encrypt", response_model=HybridEncryptResponse)
async def encrypt_file(
    file: UploadFile = File(...),
    public_key_pem: str = Form(...),
):
    try:
        data = await file.read()
        result = hybrid_encrypt(data, public_key_pem)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    return HybridEncryptResponse(
        ciphertext_b64=base64.b64encode(result["ciphertext"]).decode(),
        encrypted_aes_key_b64=base64.b64encode(result["encrypted_aes_key"]).decode(),
        iv_b64=base64.b64encode(result["iv"]).decode(),
        sha256=result["sha256"],
        size_bytes=len(result["ciphertext"]),
    )


@router.post("/decrypt", response_model=HybridDecryptResponse)
async def decrypt_file(
    ciphertext_b64: str = Form(...),
    encrypted_aes_key_b64: str = Form(...),
    iv_b64: str = Form(...),
    private_key_pem: str = Form(...),
    original_sha256: str = Form(None),
):
    try:
        ciphertext = base64.b64decode(ciphertext_b64)
        encrypted_aes_key = base64.b64decode(encrypted_aes_key_b64)
        iv = base64.b64decode(iv_b64)
        result = hybrid_decrypt(ciphertext, encrypted_aes_key, iv, private_key_pem)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Decryption failed: {str(e)}")

    verified = (original_sha256 == result["sha256"]) if original_sha256 else False
    return HybridDecryptResponse(
        plaintext_b64=base64.b64encode(result["plaintext"]).decode(),
        sha256=result["sha256"],
        size_bytes=len(result["plaintext"]),
        verified=verified,
    )
