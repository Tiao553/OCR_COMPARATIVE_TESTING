from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field, ConfigDict


class OCRResult(BaseModel):
    engine: str = Field(description="Nome do engine de OCR usado.")
    text: str = Field(description="Texto retornado pelo OCR.")
    confidence: Optional[float] = Field(
        default=None, description="Confiança média, se o engine reportar."
    )
    meta: Dict[str, Any] = Field(
        default_factory=dict, description="Metadados específicos do engine."
    )


class EvaluationRequest(BaseModel):
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "reference": "texto de referência (ground truth)",
                "results": [
                    {
                        "engine": "paddle",
                        "text": "texto retornado pelo OCR",
                        "confidence": 0.9,
                        "meta": {"lang": "pt"},
                    }
                ],
            }
        }
    )
    reference: str = Field(
        description="Texto de referência (ground truth) para cálculo de métricas."
    )
    results: List[OCRResult] = Field(
        description="Lista de saídas de OCR para comparar com a referência."
    )


class EvaluationMetrics(BaseModel):
    cer: Optional[float] = Field(
        description="Character Error Rate; None se não houver referência."
    )
    wer: Optional[float] = Field(
        description="Word Error Rate; None se não houver referência."
    )
    levenshtein: int = Field(description="Distância de edição entre ref e hipótese.")
    ref_length: int = Field(description="Tamanho da referência (caracteres).")
    hyp_length: int = Field(description="Tamanho da hipótese (caracteres).")


class EvaluationResponseItem(BaseModel):
    engine: str = Field(description="Engine avaliada.")
    metrics: EvaluationMetrics
    details: Dict[str, Any] = Field(
        default_factory=dict, description="Heurísticas adicionais."
    )


class EvaluationResponse(BaseModel):
    evaluations: List[EvaluationResponseItem]
