from typing import Dict, Any
from .base import OCREngine

class PaddleEngine(OCREngine):
    def process(self, file_bytes: bytes, filename: str) -> Dict[str, Any]:
        try:
            from paddleocr import PaddleOCR
        except Exception as e:
            return {
                "engine": "paddle",
                "text": "",
                "confidence": None,
                "meta": {"error": f"Failed to import PaddleOCR: {e}"},
            }

        ocr = PaddleOCR(use_angle_cls=True, lang="en", show_log=False)
        images = self._load_images(file_bytes, filename)
        texts = []
        confidences = []

        for img in images:
            result = ocr.ocr(img, cls=True)
            if not result or not result[0]:
                continue
            for line in result[0]:
                texts.append(line[1][0])
                confidences.append(line[1][1])

        text = "\n".join(texts)
        conf = sum(confidences) / len(confidences) if confidences else None
        
        return {
            "engine": "paddle",
            "text": text,
            "confidence": conf,
            "meta": {}
        }
