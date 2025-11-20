from typing import Dict, Any
from .base import OCREngine

class TesseractEngine(OCREngine):
    def process(self, file_bytes: bytes, filename: str) -> Dict[str, Any]:
        try:
            import pytesseract
        except Exception as e:
            return {
                "engine": "tesseract",
                "text": "",
                "confidence": None,
                "meta": {"error": f"Failed to import pytesseract: {e}"},
            }

        images = self._load_images(file_bytes, filename)
        texts = []
        for img in images:
            texts.append(pytesseract.image_to_string(img))
        
        return {
            "engine": "tesseract",
            "text": "\n".join(texts),
            "confidence": None,
            "meta": {},
        }
