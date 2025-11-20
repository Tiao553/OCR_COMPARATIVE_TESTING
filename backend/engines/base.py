from abc import ABC, abstractmethod
from typing import Dict, Any, List
import io
from PIL import Image

try:
    from pdf2image import convert_from_bytes
except Exception:
    convert_from_bytes = None


class OCREngine(ABC):
    """
    Abstract base class for OCR engines.
    """

    def _load_images(self, file_bytes: bytes, filename: str) -> List[Image.Image]:
        """
        Helper to load images from PDF or image bytes.
        """
        name = filename.lower()
        if name.endswith(".pdf"):
            if not convert_from_bytes:
                raise RuntimeError("pdf2image not available for PDF processing.")
            return convert_from_bytes(file_bytes)
        
        # Single image (png/jpg/jpeg)
        return [Image.open(io.BytesIO(file_bytes)).convert("RGB")]

    @abstractmethod
    def process(self, file_bytes: bytes, filename: str) -> Dict[str, Any]:
        """
        Process the file and return the OCR result.
        Expected return format:
        {
            "engine": str,
            "text": str,
            "confidence": float | None,
            "meta": dict
        }
        """
        pass
