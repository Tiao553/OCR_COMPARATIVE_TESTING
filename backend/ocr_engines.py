"""
Wrappers simples para engines de OCR. Implementações focam em CPU e carregamento preguiçoso.
Cada função retorna um dicionário padronizado: {"engine": str, "text": str, "confidence": float|None, "meta": dict}
"""
from __future__ import annotations

import io
from typing import Dict, Any, List

from PIL import Image

try:
    from pdf2image import convert_from_bytes
except Exception:  # pragma: no cover - dependência opcional
    convert_from_bytes = None


def _load_images(file_bytes: bytes, filename: str) -> List[Image.Image]:
    name = filename.lower()
    if name.endswith(".pdf"):
        if not convert_from_bytes:
            raise RuntimeError("pdf2image não disponível para PDFs.")
        return convert_from_bytes(file_bytes)
    # imagem única (png/jpg/jpeg) ou texto convertido em imagem básica
    return [Image.open(io.BytesIO(file_bytes)).convert("RGB")]


def run_paddle(file_bytes: bytes, filename: str) -> Dict[str, Any]:
    try:
        from paddleocr import PaddleOCR
    except Exception as e:  # pragma: no cover
        return {
            "engine": "paddle",
            "text": "",
            "confidence": None,
            "meta": {"error": f"Falha ao importar PaddleOCR: {e}"},
        }
    ocr = PaddleOCR(use_angle_cls=True, lang="en")
    images = _load_images(file_bytes, filename)
    texts = []
    confidences = []
    for img in images:
        result = ocr.ocr(img, cls=True)
        for line in result[0]:
            texts.append(line[1][0])
            confidences.append(line[1][1])
    text = "\n".join(texts)
    conf = sum(confidences) / len(confidences) if confidences else None
    return {"engine": "paddle", "text": text, "confidence": conf, "meta": {}}


def run_easy(file_bytes: bytes, filename: str) -> Dict[str, Any]:
    try:
        import easyocr
    except Exception as e:  # pragma: no cover
        return {
            "engine": "easy",
            "text": "",
            "confidence": None,
            "meta": {"error": f"Falha ao importar EasyOCR: {e}"},
        }
    reader = easyocr.Reader(["en"], gpu=False)
    images = _load_images(file_bytes, filename)
    texts = []
    confidences = []
    for img in images:
        res = reader.readtext(img)
        for _, txt, conf in res:
            texts.append(txt)
            confidences.append(conf)
    text = "\n".join(texts)
    conf = sum(confidences) / len(confidences) if confidences else None
    return {"engine": "easy", "text": text, "confidence": conf, "meta": {}}


def run_tesseract(file_bytes: bytes, filename: str) -> Dict[str, Any]:
    try:
        import pytesseract
    except Exception as e:  # pragma: no cover
        return {
            "engine": "tesseract",
            "text": "",
            "confidence": None,
            "meta": {"error": f"Falha ao importar pytesseract: {e}"},
        }
    images = _load_images(file_bytes, filename)
    texts = []
    for img in images:
        texts.append(pytesseract.image_to_string(img))
    return {
        "engine": "tesseract",
        "text": "\n".join(texts),
        "confidence": None,
        "meta": {},
    }


def run_deepseek(file_bytes: bytes, filename: str) -> Dict[str, Any]:
    # Placeholder: substituir pela integração real do DeepSeek OCR.
    return {
        "engine": "deepseek",
        "text": "",
        "confidence": None,
        "meta": {"note": "DeepSeek OCR ainda não implementado."},
    }
