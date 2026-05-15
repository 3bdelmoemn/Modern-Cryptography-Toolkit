# 🔐 Modern Cryptography Toolkit

University-level cryptography project demonstrating AES-256, DES, RSA, Hybrid Encryption, and SHA-256 integrity verification.

## Features

| Feature | Algorithm | Mode |
|---|---|---|
| Symmetric Encryption | AES-256 | CBC + random IV |
| Legacy Cipher | DES | CBC |
| Asymmetric | RSA | OAEP + SHA-256 |
| Hybrid | AES + RSA | File encryption |
| Integrity | SHA-256 | Verification |
| Benchmark | AES vs DES | Performance comparison |

## Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Start the FastAPI backend
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

API docs available at: http://localhost:8000/docs

### 3. Start the Streamlit frontend
```bash
streamlit run frontend/app.py
```

## Project Structure

```
crypto_project/
├── app/
│   ├── api/routers/
│   │   ├── aes_router.py       # AES-256-CBC endpoints
│   │   ├── des_router.py       # DES-CBC endpoints
│   │   ├── rsa_router.py       # RSA key gen + encrypt/decrypt
│   │   ├── hybrid_router.py    # Hybrid AES+RSA encryption
│   │   ├── benchmark_router.py # Performance benchmarks
│   │   └── hash_router.py      # SHA-256 hashing/verification
│   ├── services/
│   │   ├── aes_service.py
│   │   ├── des_service.py
│   │   ├── rsa_service.py
│   │   ├── hybrid_service.py
│   │   └── benchmark_service.py
│   ├── models/schemas.py
│   ├── utils/
│   │   ├── crypto_utils.py
│   │   └── file_utils.py
│   └── main.py
├── frontend/
│   └── app.py                  # Streamlit UI
├── storage/
│   ├── uploads/
│   ├── encrypted/
│   ├── decrypted/
│   └── keys/
└── requirements.txt
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/aes/encrypt` | AES-256 file encryption |
| POST | `/api/v1/aes/decrypt` | AES-256 decryption |
| POST | `/api/v1/des/encrypt` | DES file encryption |
| POST | `/api/v1/des/decrypt` | DES decryption |
| POST | `/api/v1/rsa/generate-keys` | RSA key pair generation |
| POST | `/api/v1/hybrid/encrypt` | Hybrid (AES+RSA) encryption |
| POST | `/api/v1/hybrid/decrypt` | Hybrid decryption |
| POST | `/api/v1/hash/sha256` | Compute SHA-256 |
| POST | `/api/v1/hash/verify` | Verify file integrity |
| GET  | `/api/v1/benchmark/run` | AES vs DES benchmark |

## Security Notes

- **AES-256-CBC**: Random IV per encryption, PKCS7 padding
- **DES**: Legacy only — 56-bit key is cryptographically broken
- **RSA**: OAEP padding with SHA-256 hash
- **Hybrid**: Best of both worlds — speed of AES + key security of RSA
