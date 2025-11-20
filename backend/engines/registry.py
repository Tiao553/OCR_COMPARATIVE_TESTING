from typing import Dict, Type
from .base import OCREngine
from .paddle_engine import PaddleEngine
from .easy_engine import EasyEngine
from .tesseract_engine import TesseractEngine
from .deepseek_engine import DeepSeekEngine
from .chandra_engine import ChandraEngine

class EngineRegistry:
    _engines: Dict[str, Type[OCREngine]] = {
        "paddle": PaddleEngine,
        "easy": EasyEngine,
        "tesseract": TesseractEngine,
        "deepseek": DeepSeekEngine,
        "chandra": ChandraEngine,
    }

    @classmethod
    def get_engine(cls, name: str) -> OCREngine:
        engine_cls = cls._engines.get(name)
        if not engine_cls:
            raise ValueError(f"Engine '{name}' not supported.")
        return engine_cls()

    @classmethod
    def list_engines(cls):
        return list(cls._engines.keys())
