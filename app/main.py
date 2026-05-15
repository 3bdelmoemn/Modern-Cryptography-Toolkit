from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routers import (
    aes_router, des_router, rsa_router,
    hybrid_router, benchmark_router, hash_router,
)

app = FastAPI(
    title="Cryptography Lib Lab",
    description="University-level cryptography API: AES, DES, RSA, Hybrid, SHA-256",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(aes_router, prefix="/api/v1")
app.include_router(des_router, prefix="/api/v1")
app.include_router(rsa_router, prefix="/api/v1")
app.include_router(hybrid_router, prefix="/api/v1")
app.include_router(benchmark_router, prefix="/api/v1")
app.include_router(hash_router, prefix="/api/v1")


@app.get("/")
async def root():
    return {
        "name": "Cryptography Lib Lab",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": ["/api/v1/aes", "/api/v1/des", "/api/v1/rsa", "/api/v1/hybrid", "/api/v1/benchmark", "/api/v1/hash"],
    }


@app.get("/health")
async def health():
    return {"status": "ok"}
