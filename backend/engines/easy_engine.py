from typing import Dict, Any
from .base import OCREngine

class EasyEngine(OCREngine):
    def process(self, file_bytes: bytes, filename: str) -> Dict[str, Any]:
        try:
            import easyocr
        except Exception as e:
            return {
                "engine": "easy",
                "text": "",
                "confidence": None,
                "meta": {"error": f"Failed to import EasyOCR: {e}"},
            }

        reader = easyocr.Reader(["en"], gpu=False)
        images = self._load_images(file_bytes, filename)
        texts = []
        confidences = []

        for img in images:
            res = reader.readtext(img)
            for _, txt, conf in res:
                texts.append(txt)
                confidences.append(conf)

        text = "\n".join(texts)
        conf = sum(confidences) / len(confidences) if confidences else None
        
        return {
            "engine": "easy",
            "text": text,
            "confidence": conf,
            "meta": {}
        }
