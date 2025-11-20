from typing import List
from ..models import OCRResult
from ..engines import EngineRegistry

def run_ocr(file_bytes: bytes, filename: str, engines: List[str]) -> List[OCRResult]:
    results: List[OCRResult] = []
    for engine_name in engines:
        try:
            engine = EngineRegistry.get_engine(engine_name)
            raw = engine.process(file_bytes, filename)
            results.append(
                OCRResult(
                    engine=raw.get("engine", engine_name),
                    text=raw.get("text", ""),
                    confidence=raw.get("confidence"),
                    meta=raw.get("meta", {}),
                )
            )
        except ValueError as e:
             # Handle invalid engine name gracefully or re-raise
             # For now, we'll append an error result
            results.append(
                OCRResult(
                    engine=engine_name,
                    text="",
                    confidence=None,
                    meta={"error": str(e)}
                )
            )
        except Exception as e:
            results.append(
                OCRResult(
                    engine=engine_name,
                    text="",
                    confidence=None,
                    meta={"error": f"Unexpected error: {str(e)}"}
                )
            )

    return results
