import os, requests

BASE = os.getenv("CHANDRA_BASE_URL", "http://localhost:9000")
API_KEY = os.getenv("CHANDRA_API_KEY", "")
MODE = os.getenv("CHANDRA_MODE", "auto")

def chandra_extract(file_bytes: bytes, filename: str, mode: str = None):
    mode = mode or MODE
    headers = {"Authorization": f"Bearer {API_KEY}"} if API_KEY else {}
    files = {"file": (filename, file_bytes)}
    data = {"mode": mode}
    resp = requests.post(f"{BASE}/v1/extract", headers=headers, files=files, data=data, timeout=60)
    resp.raise_for_status()
    return resp.json()
