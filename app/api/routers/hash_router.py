from fastapi import APIRouter, UploadFile, File, Form
from app.utils.crypto_utils import sha256_hash
from app.models.schemas import HashResponse

router = APIRouter(prefix="/hash", tags=["Hash"])


@router.post("/sha256", response_model=HashResponse)
async def compute_hash(file: UploadFile = File(...)):
    data = await file.read()
    return HashResponse(sha256=sha256_hash(data), size_bytes=len(data))


@router.post("/verify")
async def verify_hash(
    file: UploadFile = File(...),
    expected_sha256: str = Form(...),
):
    data = await file.read()
    actual = sha256_hash(data)
    return {
        "expected": expected_sha256,
        "actual": actual,
        "verified": actual == expected_sha256,
        "size_bytes": len(data),
    }
