import streamlit as st
import requests
import base64
import json
import io
import time

API_BASE = "http://localhost:8000/api/v1"

# ─── PAGE CONFIG ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Cryptography Lib Lab",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── GLOBAL CSS ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Rajdhani:wght@400;500;600;700&family=Exo+2:wght@300;400;600&display=swap');

/* ── Reset & base ── */
*, *::before, *::after { box-sizing: border-box; }

html, body, [data-testid="stAppViewContainer"] {
    background: #050a0f !important;
    color: #c8d8e8 !important;
}

[data-testid="stAppViewContainer"] {
    background:
        radial-gradient(ellipse 80% 50% at 20% 10%, rgba(0,200,150,0.04) 0%, transparent 60%),
        radial-gradient(ellipse 60% 40% at 80% 90%, rgba(0,120,255,0.05) 0%, transparent 60%),
        #050a0f !important;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #060d14 0%, #040a10 100%) !important;
    border-right: 1px solid #0d2030 !important;
}

/* ── Typography ── */
h1, h2, h3, h4 {
    font-family: 'Rajdhani', sans-serif !important;
    letter-spacing: 0.05em;
}
p, span, div, label, .stMarkdown {
    font-family: 'Exo 2', sans-serif !important;
}
code, pre, .stCode {
    font-family: 'Share Tech Mono', monospace !important;
}

/* ── Sidebar nav items ── */
[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] .stRadio label {
    font-family: 'Rajdhani', sans-serif !important;
    font-size: 14px;
    color: #5a8aa0 !important;
    text-transform: uppercase;
    letter-spacing: 0.1em;
}

/* ── Buttons ── */
.stButton > button {
    font-family: 'Rajdhani', sans-serif !important;
    font-weight: 600;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    background: linear-gradient(135deg, #003822 0%, #005530 100%) !important;
    border: 1px solid #00c878 !important;
    color: #00ff99 !important;
    border-radius: 3px !important;
    padding: 0.5rem 1.4rem !important;
    transition: all 0.2s ease;
    box-shadow: 0 0 12px rgba(0,200,120,0.15);
}
.stButton > button:hover {
    background: linear-gradient(135deg, #005530 0%, #007744 100%) !important;
    box-shadow: 0 0 20px rgba(0,200,120,0.35) !important;
    transform: translateY(-1px);
}

/* ── Inputs ── */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea,
.stSelectbox > div > div {
    background: #070f18 !important;
    border: 1px solid #0d2030 !important;
    border-radius: 3px !important;
    color: #8ecfdf !important;
    font-family: 'Share Tech Mono', monospace !important;
}
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: #00c878 !important;
    box-shadow: 0 0 0 2px rgba(0,200,120,0.15) !important;
}

/* ── File uploader ── */
[data-testid="stFileUploadDropzone"] {
    background: #070f18 !important;
    border: 1px dashed #1a3a50 !important;
    border-radius: 4px !important;
}
[data-testid="stFileUploadDropzone"]:hover {
    border-color: #00c878 !important;
    background: #08141e !important;
}

/* ── Cards ── */
.crypto-card {
    background: linear-gradient(135deg, #070f18 0%, #080e15 100%);
    border: 1px solid #0d2030;
    border-radius: 4px;
    padding: 1.5rem;
    margin: 0.5rem 0;
    position: relative;
    overflow: hidden;
}
.crypto-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, transparent, #00c878, transparent);
}

/* ── Status badges ── */
.badge-success {
    display: inline-block;
    background: rgba(0,200,120,0.12);
    border: 1px solid #00c878;
    color: #00ff99;
    padding: 2px 10px;
    border-radius: 2px;
    font-family: 'Share Tech Mono', monospace;
    font-size: 12px;
    letter-spacing: 0.1em;
}
.badge-danger {
    display: inline-block;
    background: rgba(255,60,60,0.12);
    border: 1px solid #ff4444;
    color: #ff6666;
    padding: 2px 10px;
    border-radius: 2px;
    font-family: 'Share Tech Mono', monospace;
    font-size: 12px;
    letter-spacing: 0.1em;
}
.badge-info {
    display: inline-block;
    background: rgba(0,150,255,0.12);
    border: 1px solid #0096ff;
    color: #40b4ff;
    padding: 2px 10px;
    border-radius: 2px;
    font-family: 'Share Tech Mono', monospace;
    font-size: 12px;
    letter-spacing: 0.1em;
}

/* ── Page title ── */
.page-title {
    font-family: 'Rajdhani', sans-serif;
    font-size: 2.2rem;
    font-weight: 700;
    letter-spacing: 0.15em;
    color: #00ff99;
    text-shadow: 0 0 20px rgba(0,200,120,0.4);
    border-bottom: 1px solid #0d2030;
    padding-bottom: 0.5rem;
    margin-bottom: 1.5rem;
}

/* ── Section label ── */
.section-label {
    font-family: 'Share Tech Mono', monospace;
    font-size: 11px;
    color: #3a6080;
    text-transform: uppercase;
    letter-spacing: 0.2em;
    margin-bottom: 0.3rem;
}

/* ── Hash display ── */
.hash-display {
    font-family: 'Share Tech Mono', monospace;
    font-size: 12px;
    color: #40b4ff;
    background: #040a10;
    border: 1px solid #0d2030;
    border-radius: 3px;
    padding: 8px 12px;
    word-break: break-all;
    letter-spacing: 0.05em;
}

/* ── Metric box ── */
.metric-box {
    background: #060d14;
    border: 1px solid #0d2030;
    border-radius: 3px;
    padding: 1rem;
    text-align: center;
}
.metric-value {
    font-family: 'Rajdhani', sans-serif;
    font-size: 2rem;
    font-weight: 700;
    color: #00ff99;
    line-height: 1;
}
.metric-label {
    font-family: 'Share Tech Mono', monospace;
    font-size: 10px;
    color: #3a6080;
    text-transform: uppercase;
    letter-spacing: 0.15em;
    margin-top: 4px;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: #040a10; }
::-webkit-scrollbar-thumb { background: #0d2030; border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: #1a3a50; }

/* ── Divider ── */
hr { border-color: #0d2030 !important; }

/* ── Expander ── */
[data-testid="stExpander"] {
    background: #070f18 !important;
    border: 1px solid #0d2030 !important;
    border-radius: 4px !important;
}

/* ── Download button ── */
[data-testid="stDownloadButton"] button {
    background: linear-gradient(135deg, #001833 0%, #002244 100%) !important;
    border: 1px solid #0066cc !important;
    color: #40b4ff !important;
}
[data-testid="stDownloadButton"] button:hover {
    box-shadow: 0 0 20px rgba(0,100,255,0.35) !important;
}

/* ── Spinner ── */
.stSpinner { color: #00c878 !important; }

/* ── Alert / info boxes ── */
.stAlert { border-radius: 3px !important; }

/* ── Sidebar title ── */
.sidebar-title {
    font-family: 'Rajdhani', sans-serif;
    font-size: 1.4rem;
    font-weight: 700;
    color: #00ff99;
    letter-spacing: 0.15em;
    text-align: center;
    padding: 1rem 0 0.5rem;
    text-shadow: 0 0 12px rgba(0,200,120,0.3);
}
.sidebar-sub {
    font-family: 'Share Tech Mono', monospace;
    font-size: 10px;
    color: #2a5060;
    text-align: center;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    margin-bottom: 1.5rem;
}
</style>
""", unsafe_allow_html=True)


# ─── HELPERS ────────────────────────────────────────────────────────────────
def api(method: str, path: str, **kwargs):
    try:
        r = requests.request(method, f"{API_BASE}{path}", timeout=30, **kwargs)
        r.raise_for_status()
        return r.json()
    except requests.exceptions.ConnectionError:
        st.error("⚠ Cannot connect to API. Start the backend: `uvicorn app.main:app --reload`")
        return None
    except Exception as e:
        st.error(f"API error: {e}")
        return None


def b64enc(b: bytes) -> str:
    return base64.b64encode(b).decode()


def b64dec(s: str) -> bytes:
    return base64.b64decode(s)


def render_card(content_fn, title: str = ""):
    st.markdown(f'<div class="crypto-card">', unsafe_allow_html=True)
    if title:
        st.markdown(f'<div class="section-label">{title}</div>', unsafe_allow_html=True)
    content_fn()
    st.markdown('</div>', unsafe_allow_html=True)


def show_hash(label: str, value: str):
    st.markdown(f'<div class="section-label">{label}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="hash-display">{value}</div>', unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)


def download_b64(label: str, b64_data: str, filename: str, mime: str = "application/octet-stream"):
    raw = b64dec(b64_data)
    st.download_button(label, raw, file_name=filename, mime=mime)


# ─── SIDEBAR ────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="sidebar-title">🔐 CRYPTO LAB</div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-sub">v1.0 · University Edition</div>', unsafe_allow_html=True)

    page = st.radio(
        "NAVIGATE",
        [
            "🏠  Overview",
            "🔒  AES Encryption",
            "🗝  DES Encryption",
            "🔑  RSA Key Gen",
            "⚡  Hybrid Encrypt",
            "🔍  SHA-256 Verify",
            "📊  Benchmark",
        ],
        label_visibility="visible",
    )

    st.markdown("---")
    st.markdown(
        '<div style="font-family:\'Share Tech Mono\',monospace;font-size:10px;color:#1a3a50;text-align:center;">'
        'AES-256 · DES · RSA-2048<br>SHA-256 · Hybrid Encryption'
        '</div>',
        unsafe_allow_html=True,
    )


# ─── OVERVIEW ───────────────────────────────────────────────────────────────
if "Overview" in page:
    st.markdown('<div class="page-title">CRYPTOGRAPHY LIB LAB</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="metric-box">
            <div class="metric-value">6</div>
            <div class="metric-label">Algorithms</div>
        </div>""", unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="metric-box">
            <div class="metric-value">256</div>
            <div class="metric-label">AES Key Bits</div>
        </div>""", unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class="metric-box">
            <div class="metric-value">2048</div>
            <div class="metric-label">RSA Key Bits</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("""
        <div class="crypto-card">
        <div class="section-label">Symmetric Ciphers</div>
        <p style="color:#8ecfdf;margin:0.8rem 0 0.4rem;font-family:'Rajdhani',sans-serif;font-size:1.1rem;font-weight:600;">AES-256-CBC</p>
        <p style="color:#5a8aa0;font-size:0.9rem;margin:0;">Advanced Encryption Standard with 256-bit key, CBC mode, random IV, PKCS7 padding. Industry standard for symmetric encryption.</p>
        <p style="color:#8ecfdf;margin:0.8rem 0 0.4rem;font-family:'Rajdhani',sans-serif;font-size:1.1rem;font-weight:600;">DES-CBC</p>
        <p style="color:#5a8aa0;font-size:0.9rem;margin:0;">Data Encryption Standard — 64-bit key (56 effective). Legacy cipher included for educational comparison against AES.</p>
        </div>
        """, unsafe_allow_html=True)

    with col_b:
        st.markdown("""
        <div class="crypto-card">
        <div class="section-label">Asymmetric & Hybrid</div>
        <p style="color:#8ecfdf;margin:0.8rem 0 0.4rem;font-family:'Rajdhani',sans-serif;font-size:1.1rem;font-weight:600;">RSA-2048 + OAEP</p>
        <p style="color:#5a8aa0;font-size:0.9rem;margin:0;">Public/private key pair generation. OAEP padding with SHA-256. Used to securely exchange symmetric keys.</p>
        <p style="color:#8ecfdf;margin:0.8rem 0 0.4rem;font-family:'Rajdhani',sans-serif;font-size:1.1rem;font-weight:600;">Hybrid (AES + RSA)</p>
        <p style="color:#5a8aa0;font-size:0.9rem;margin:0;">Best-of-both: encrypt data with AES-256, protect the AES key with RSA. SHA-256 integrity verification included.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-label">API Health Check</div>', unsafe_allow_html=True)
    if st.button("▶  PING BACKEND"):
        try:
            r = requests.get("http://localhost:8000/health", timeout=5)
            if r.status_code == 200:
                st.markdown('<span class="badge-success">✓ API ONLINE</span>', unsafe_allow_html=True)
            else:
                st.markdown('<span class="badge-danger">✗ API ERROR</span>', unsafe_allow_html=True)
        except requests.exceptions.ConnectionError:
            st.error("⚠ Cannot connect. Start backend: `uvicorn app.main:app --reload`")


# ─── AES ────────────────────────────────────────────────────────────────────
elif "AES" in page:
    st.markdown('<div class="page-title">AES-256 ENCRYPTION</div>', unsafe_allow_html=True)

    tab_enc, tab_dec = st.tabs(["🔒  ENCRYPT", "🔓  DECRYPT"])

    with tab_enc:
        st.markdown('<div class="section-label">Upload file to encrypt</div>', unsafe_allow_html=True)
        file = st.file_uploader("", type=None, key="aes_enc_file")

        if file and st.button("⚡  ENCRYPT WITH AES-256", key="aes_enc_btn"):
            with st.spinner("Encrypting..."):
                resp = api("POST", "/aes/encrypt", files={"file": (file.name, file.read())})
            if resp:
                st.success("Encryption complete")
                show_hash("SHA-256 of plaintext", resp["sha256"])

                col1, col2 = st.columns(2)
                with col1:
                    st.markdown(f'<div class="section-label">IV (base64)</div>', unsafe_allow_html=True)
                    st.code(resp["iv_b64"], language=None)
                with col2:
                    st.markdown(f'<div class="section-label">Ciphertext size</div>', unsafe_allow_html=True)
                    st.markdown(f'<div class="metric-box"><div class="metric-value">{resp["size_bytes"]}</div><div class="metric-label">bytes</div></div>', unsafe_allow_html=True)

                st.markdown("<br>", unsafe_allow_html=True)
                st.markdown("**Save these values for decryption:**")
                with st.expander("🔑 Encryption Artefacts (JSON)"):
                    st.json(resp)

                download_b64("⬇  Download Ciphertext", resp["ciphertext_b64"], f"{file.name}.aes.bin")

    with tab_dec:
        st.markdown('<div class="section-label">Paste values from encryption</div>', unsafe_allow_html=True)
        ciphertext_b64 = st.text_area("Ciphertext (base64)", key="aes_dec_ct", height=100)
        key_b64 = st.text_input("AES Key (base64)", key="aes_dec_key", type="password")
        iv_b64 = st.text_input("IV (base64)", key="aes_dec_iv")
        orig_sha = st.text_input("Original SHA-256 (optional — for verification)", key="aes_dec_sha")

        if st.button("🔓  DECRYPT", key="aes_dec_btn"):
            if not all([ciphertext_b64, key_b64, iv_b64]):
                st.warning("Fill in ciphertext, key, and IV.")
            else:
                with st.spinner("Decrypting..."):
                    resp = api("POST", "/aes/decrypt", data={
                        "ciphertext_b64": ciphertext_b64,
                        "key_b64": key_b64,
                        "iv_b64": iv_b64,
                        "original_sha256": orig_sha or "",
                    })
                if resp:
                    show_hash("SHA-256 of decrypted data", resp["sha256"])
                    if orig_sha:
                        if resp["verified"]:
                            st.markdown('<span class="badge-success">✓ INTEGRITY VERIFIED</span>', unsafe_allow_html=True)
                        else:
                            st.markdown('<span class="badge-danger">✗ INTEGRITY MISMATCH</span>', unsafe_allow_html=True)
                    download_b64("⬇  Download Decrypted File", resp["plaintext_b64"], "decrypted_aes")


# ─── DES ────────────────────────────────────────────────────────────────────
elif "DES" in page:
    st.markdown('<div class="page-title">DES ENCRYPTION</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="crypto-card">
    <span class="badge-danger">⚠ LEGACY CIPHER</span>
    <p style="color:#5a8aa0;font-size:0.9rem;margin-top:0.5rem;margin-bottom:0;">
    DES uses a 56-bit effective key and is considered cryptographically broken. 
    Included here for <strong style="color:#8ecfdf">educational comparison</strong> with AES only. 
    Never use DES in production systems.
    </p>
    </div>
    """, unsafe_allow_html=True)

    tab_enc, tab_dec = st.tabs(["🔒  ENCRYPT", "🔓  DECRYPT"])

    with tab_enc:
        file = st.file_uploader("File to encrypt", type=None, key="des_enc_file")
        if file and st.button("⚡  ENCRYPT WITH DES", key="des_enc_btn"):
            with st.spinner("Encrypting..."):
                resp = api("POST", "/des/encrypt", files={"file": (file.name, file.read())})
            if resp:
                st.success("DES encryption complete")
                show_hash("SHA-256 of plaintext", resp["sha256"])
                with st.expander("🔑 Encryption Artefacts"):
                    st.json(resp)
                download_b64("⬇  Download DES Ciphertext", resp["ciphertext_b64"], f"{file.name}.des.bin")

    with tab_dec:
        ct = st.text_area("Ciphertext (base64)", key="des_dec_ct", height=100)
        k = st.text_input("DES Key (base64)", key="des_dec_key", type="password")
        iv = st.text_input("IV (base64)", key="des_dec_iv")
        orig = st.text_input("Original SHA-256 (optional)", key="des_dec_sha")
        if st.button("🔓  DECRYPT", key="des_dec_btn"):
            if not all([ct, k, iv]):
                st.warning("Fill all required fields.")
            else:
                with st.spinner("Decrypting..."):
                    resp = api("POST", "/des/decrypt", data={"ciphertext_b64": ct, "key_b64": k, "iv_b64": iv, "original_sha256": orig})
                if resp:
                    show_hash("SHA-256 of decrypted", resp["sha256"])
                    if orig:
                        badge = "badge-success" if resp["verified"] else "badge-danger"
                        label = "✓ VERIFIED" if resp["verified"] else "✗ MISMATCH"
                        st.markdown(f'<span class="{badge}">{label}</span>', unsafe_allow_html=True)
                    download_b64("⬇  Download Decrypted File", resp["plaintext_b64"], "decrypted_des")


# ─── RSA ────────────────────────────────────────────────────────────────────
elif "RSA" in page:
    st.markdown('<div class="page-title">RSA KEY GENERATION</div>', unsafe_allow_html=True)

    col_l, col_r = st.columns([1, 2])
    with col_l:
        key_size = st.selectbox("Key Size (bits)", [1024, 2048, 4096], index=1)
        st.markdown("""
        <div class="crypto-card">
        <div class="section-label">Key Info</div>
        <p style="color:#5a8aa0;font-size:0.85rem;margin:0.5rem 0 0;">
        <strong style="color:#8ecfdf">1024</strong> — Fast, less secure<br>
        <strong style="color:#00ff99">2048</strong> — Recommended<br>
        <strong style="color:#8ecfdf">4096</strong> — Maximum security<br><br>
        Uses PKCS#1 OAEP with SHA-256.
        </p>
        </div>
        """, unsafe_allow_html=True)

    with col_r:
        if st.button("⚡  GENERATE RSA KEY PAIR", key="rsa_gen"):
            with st.spinner(f"Generating {key_size}-bit RSA keys..."):
                resp = api("POST", f"/rsa/generate-keys?key_size={key_size}")
            if resp:
                st.success(f"RSA-{key_size} key pair generated")
                st.session_state["rsa_pub"] = resp["public_key_pem"]
                st.session_state["rsa_priv"] = resp["private_key_pem"]

        if "rsa_pub" in st.session_state:
            col1, col2 = st.columns(2)
            with col1:
                st.markdown('<div class="section-label">Public Key</div>', unsafe_allow_html=True)
                st.code(st.session_state["rsa_pub"], language=None)
                st.download_button("⬇  Save Public Key", st.session_state["rsa_pub"], "public_key.pem", "text/plain")
            with col2:
                st.markdown('<div class="section-label">Private Key</div>', unsafe_allow_html=True)
                st.code(st.session_state["rsa_priv"][:200] + "\n...", language=None)
                st.download_button("⬇  Save Private Key", st.session_state["rsa_priv"], "private_key.pem", "text/plain")


# ─── HYBRID ─────────────────────────────────────────────────────────────────
elif "Hybrid" in page:
    st.markdown('<div class="page-title">HYBRID ENCRYPTION</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="crypto-card">
    <div class="section-label">How it works</div>
    <p style="color:#5a8aa0;font-size:0.9rem;margin:0.6rem 0 0;">
    <strong style="color:#00ff99">1.</strong> Generate a random AES-256 key<br>
    <strong style="color:#00ff99">2.</strong> Encrypt your file with AES-256-CBC<br>
    <strong style="color:#00ff99">3.</strong> Encrypt the AES key with the recipient's RSA public key<br>
    <strong style="color:#00ff99">4.</strong> Only the private key holder can decrypt the AES key → then the file
    </p>
    </div>
    """, unsafe_allow_html=True)

    tab_enc, tab_dec = st.tabs(["🔒  ENCRYPT", "🔓  DECRYPT"])

    with tab_enc:
        file = st.file_uploader("File to encrypt", key="hyb_enc_file")
        pub_key = st.text_area("RSA Public Key (PEM)", key="hyb_pub", height=150,
                               placeholder="-----BEGIN PUBLIC KEY-----\n...\n-----END PUBLIC KEY-----")

        if file and pub_key and st.button("⚡  HYBRID ENCRYPT", key="hyb_enc_btn"):
            with st.spinner("Encrypting..."):
                resp = api("POST", "/hybrid/encrypt",
                           files={"file": (file.name, file.read())},
                           data={"public_key_pem": pub_key})
            if resp:
                st.success("Hybrid encryption complete")
                show_hash("SHA-256 of plaintext", resp["sha256"])
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown('<div class="section-label">IV</div>', unsafe_allow_html=True)
                    st.code(resp["iv_b64"], language=None)
                with col2:
                    st.markdown('<div class="section-label">Encrypted AES Key</div>', unsafe_allow_html=True)
                    st.code(resp["encrypted_aes_key_b64"][:60] + "...", language=None)
                with st.expander("📦 Full Encryption Bundle (JSON)"):
                    st.json(resp)
                download_b64("⬇  Download Ciphertext", resp["ciphertext_b64"], f"{file.name}.hyb.bin")

    with tab_dec:
        ct = st.text_area("Ciphertext (base64)", key="hyb_dec_ct", height=80)
        enc_key = st.text_area("Encrypted AES Key (base64)", key="hyb_dec_enckey", height=80)
        iv = st.text_input("IV (base64)", key="hyb_dec_iv")
        priv_key = st.text_area("RSA Private Key (PEM)", key="hyb_priv", height=150,
                                placeholder="-----BEGIN RSA PRIVATE KEY-----\n...\n-----END RSA PRIVATE KEY-----")
        orig_sha = st.text_input("Original SHA-256 (optional)", key="hyb_dec_sha")

        if st.button("🔓  HYBRID DECRYPT", key="hyb_dec_btn"):
            if not all([ct, enc_key, iv, priv_key]):
                st.warning("Fill all required fields.")
            else:
                with st.spinner("Decrypting..."):
                    resp = api("POST", "/hybrid/decrypt", data={
                        "ciphertext_b64": ct,
                        "encrypted_aes_key_b64": enc_key,
                        "iv_b64": iv,
                        "private_key_pem": priv_key,
                        "original_sha256": orig_sha,
                    })
                if resp:
                    show_hash("SHA-256 of decrypted data", resp["sha256"])
                    if orig_sha:
                        badge = "badge-success" if resp["verified"] else "badge-danger"
                        label = "✓ INTEGRITY VERIFIED" if resp["verified"] else "✗ INTEGRITY MISMATCH"
                        st.markdown(f'<span class="{badge}">{label}</span>', unsafe_allow_html=True)
                    download_b64("⬇  Download Decrypted File", resp["plaintext_b64"], "decrypted_hybrid")


# ─── SHA-256 ─────────────────────────────────────────────────────────────────
elif "SHA" in page:
    st.markdown('<div class="page-title">SHA-256 VERIFICATION</div>', unsafe_allow_html=True)

    tab_hash, tab_verify = st.tabs(["🔍  COMPUTE HASH", "✅  VERIFY INTEGRITY"])

    with tab_hash:
        file = st.file_uploader("Upload file to hash", key="hash_file")
        if file and st.button("🔍  COMPUTE SHA-256", key="hash_btn"):
            with st.spinner("Computing..."):
                resp = api("POST", "/hash/sha256", files={"file": (file.name, file.read())})
            if resp:
                st.markdown("<br>", unsafe_allow_html=True)
                show_hash("SHA-256 Digest", resp["sha256"])
                st.markdown(f'<div class="section-label">File size: {resp["size_bytes"]} bytes</div>', unsafe_allow_html=True)

    with tab_verify:
        file2 = st.file_uploader("Upload file to verify", key="verify_file")
        expected = st.text_input("Expected SHA-256 hash", key="verify_expected",
                                 placeholder="e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")
        if file2 and expected and st.button("✅  VERIFY", key="verify_btn"):
            with st.spinner("Verifying..."):
                resp = api("POST", "/hash/verify", files={"file": (file2.name, file2.read())},
                           data={"expected_sha256": expected})
            if resp:
                show_hash("Computed SHA-256", resp["actual"])
                show_hash("Expected SHA-256", resp["expected"])
                st.markdown("<br>", unsafe_allow_html=True)
                if resp["verified"]:
                    st.markdown("""
                    <div style="background:rgba(0,200,120,0.08);border:1px solid #00c878;border-radius:4px;padding:1rem;text-align:center;">
                    <span style="font-family:'Rajdhani',sans-serif;font-size:1.4rem;font-weight:700;color:#00ff99;letter-spacing:0.1em;">
                    ✓ INTEGRITY VERIFIED — File is authentic and unmodified
                    </span>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown("""
                    <div style="background:rgba(255,60,60,0.08);border:1px solid #ff4444;border-radius:4px;padding:1rem;text-align:center;">
                    <span style="font-family:'Rajdhani',sans-serif;font-size:1.4rem;font-weight:700;color:#ff6666;letter-spacing:0.1em;">
                    ✗ INTEGRITY FAILED — Hash mismatch detected
                    </span>
                    </div>
                    """, unsafe_allow_html=True)


# ─── BENCHMARK ──────────────────────────────────────────────────────────────
elif "Benchmark" in page:
    st.markdown('<div class="page-title">AES vs DES BENCHMARK</div>', unsafe_allow_html=True)

    col_l, col_r = st.columns([1, 2])
    with col_l:
        data_size = st.slider("Test Data Size (KB)", 1, 512, 64, 1)
        st.markdown(f"""
        <div class="crypto-card">
        <div class="section-label">Test Config</div>
        <p style="color:#5a8aa0;font-size:0.85rem;margin:0.5rem 0 0;">
        Data: <strong style="color:#8ecfdf">{data_size} KB</strong><br>
        AES Mode: <strong style="color:#8ecfdf">CBC-256</strong><br>
        DES Mode: <strong style="color:#8ecfdf">CBC-64</strong><br>
        Metric: <strong style="color:#8ecfdf">ms + MB/s</strong>
        </p>
        </div>
        """, unsafe_allow_html=True)

    with col_r:
        if st.button("▶  RUN BENCHMARK", key="bench_btn"):
            with st.spinner("Benchmarking AES-256 vs DES..."):
                resp = api("GET", f"/benchmark/run?data_size_kb={data_size}")
            if resp:
                st.markdown(f'<span class="badge-info">Winner: {resp["winner"]} 🏆</span>', unsafe_allow_html=True)
                st.markdown("<br>", unsafe_allow_html=True)

                col1, col2, col3, col4 = st.columns(4)
                for col, label, val in [
                    (col1, "AES Encrypt", f'{resp["aes_encrypt_ms"]} ms'),
                    (col2, "AES Decrypt", f'{resp["aes_decrypt_ms"]} ms'),
                    (col3, "DES Encrypt", f'{resp["des_encrypt_ms"]} ms'),
                    (col4, "DES Decrypt", f'{resp["des_decrypt_ms"]} ms'),
                ]:
                    with col:
                        st.markdown(f"""
                        <div class="metric-box">
                        <div class="metric-value" style="font-size:1.4rem;">{val}</div>
                        <div class="metric-label">{label}</div>
                        </div>""", unsafe_allow_html=True)

                st.markdown("<br>", unsafe_allow_html=True)
                st.markdown('<div class="section-label">Detailed Results</div>', unsafe_allow_html=True)

                for r in resp["results"]:
                    color = "#00ff99" if "AES" in r["algorithm"] else "#ff9944"
                    st.markdown(f"""
                    <div class="crypto-card" style="padding:0.8rem 1.2rem;margin:0.3rem 0;">
                    <span style="font-family:'Rajdhani',sans-serif;font-weight:700;color:{color};font-size:1rem;">
                    {r["algorithm"]} {r["operation"].upper()}
                    </span>
                    &nbsp;&nbsp;
                    <span style="font-family:'Share Tech Mono',monospace;font-size:12px;color:#5a8aa0;">
                    {r["time_ms"]} ms &nbsp;·&nbsp; {r["throughput_mbps"]} MB/s &nbsp;·&nbsp; {r["data_size_bytes"]} bytes
                    </span>
                    </div>
                    """, unsafe_allow_html=True)

                st.markdown("<br>", unsafe_allow_html=True)
                st.markdown("""
                <div class="crypto-card">
                <div class="section-label">Analysis</div>
                <p style="color:#5a8aa0;font-size:0.9rem;margin:0.5rem 0 0;">
                <strong style="color:#00ff99">AES-256</strong> is significantly faster than DES in modern implementations because CPU manufacturers include 
                hardware AES acceleration (AES-NI instructions). DES, while simpler algorithmically, lacks this 
                hardware support. AES also provides vastly superior security with its 256-bit key vs DES's effective 56-bit key.
                </p>
                </div>
                """, unsafe_allow_html=True)