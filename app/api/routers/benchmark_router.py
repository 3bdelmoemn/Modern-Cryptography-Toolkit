from fastapi import APIRouter, HTTPException
from app.services.benchmark_service import run_benchmark

router = APIRouter(prefix="/benchmark", tags=["Benchmark"])


@router.get("/run")
async def run_benchmark_endpoint(data_size_kb: int = 64):
    if data_size_kb < 1 or data_size_kb > 1024:
        raise HTTPException(status_code=400, detail="data_size_kb must be between 1 and 1024")
    return run_benchmark(data_size_kb)
