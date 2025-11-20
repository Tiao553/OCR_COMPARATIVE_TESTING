from typing import Dict, Any, Callable, List
from ..models import OCRResult
from .chandra_service import chandra_extract
from ..ocr_engines import run_paddle, run_easy, run_tesseract, run_deepseek

ENGINE_REGISTRY: Dict[str, Callable[[bytes, str], Dict[str, Any]]] = {
    "paddle": run_paddle,
    "easy": run_easy,
    "tesseract": run_tesseract,
    "deepseek": run_deepseek,
    "chandra": lambda file_bytes, filename: chandra_extract(
        file_bytes, filename, mode=None
    ),
}


def run_ocr(file_bytes: bytes, filename: str, engines: List[str]) -> List[OCRResult]:
    results: List[OCRResult] = []
    for engine in engines:
        runner = ENGINE_REGISTRY.get(engine)
        if not runner:
            raise ValueError(f"Engine '{engine}' não suportada.")
        raw = runner(file_bytes, filename)
        results.append(
            OCRResult(
                engine=raw.get("engine", engine),
                text=raw.get("text", ""),
                confidence=raw.get("confidence"),
                meta=raw.get("meta", {}),
            )
        )
    return results
