import os
import requests
from typing import Dict, Any
from .base import OCREngine

class ChandraEngine(OCREngine):
    def __init__(self):
        self.base_url = os.getenv("CHANDRA_BASE_URL", "http://localhost:9000")
        self.api_key = os.getenv("CHANDRA_API_KEY", "")
        self.mode = os.getenv("CHANDRA_MODE", "auto")

    def process(self, file_bytes: bytes, filename: str) -> Dict[str, Any]:
        headers = {"Authorization": f"Bearer {self.api_key}"} if self.api_key else {}
        files = {"file": (filename, file_bytes)}
        data = {"mode": self.mode}
        
        try:
            resp = requests.post(
                f"{self.base_url}/v1/extract", 
                headers=headers, 
                files=files, 
                data=data, 
                timeout=60
            )
            resp.raise_for_status()
            result = resp.json()
            
            return {
                "engine": "chandra",
                "text": result.get("text", ""),
                "confidence": result.get("confidence"),
                "meta": result.get("meta", {})
            }
        except Exception as e:
            return {
                "engine": "chandra",
                "text": "",
                "confidence": None,
                "meta": {"error": f"Chandra service failed: {e}"}
            }
