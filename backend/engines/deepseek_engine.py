from typing import Dict, Any
from .base import OCREngine

class DeepSeekEngine(OCREngine):
    def process(self, file_bytes: bytes, filename: str) -> Dict[str, Any]:
        # Placeholder: replace with actual DeepSeek OCR integration.
        return {
            "engine": "deepseek",
            "text": "",
            "confidence": None,
            "meta": {"note": "DeepSeek OCR not yet implemented."},
        }
