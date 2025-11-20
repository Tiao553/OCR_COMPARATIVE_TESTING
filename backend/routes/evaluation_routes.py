from typing import Optional
from fastapi import APIRouter, Body, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from ..models import EvaluationRequest, EvaluationResponse
from ..services.evaluation_service import evaluate
from ..db.session import get_db
from ..db import crud

router = APIRouter()


@router.post(
    "",
    summary="Avalia saídas de OCR",
    description="Recebe a referência e uma lista de resultados de OCR e calcula CER, WER, Levenshtein e heurísticas básicas.",
    response_model=EvaluationResponse,
    openapi_extra={
        "requestBody": {
            "content": {
                "application/json": {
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
            }
        }
    },
)
def evaluate_endpoint(
    payload: EvaluationRequest = Body(
        ...,
        description="Referência e saídas de OCR a serem avaliadas.",
    ),
    experiment_id: Optional[str] = Query(
        default=None,
        description="ID do experimento existente para vincular avaliações. Opcional.",
    ),
    db: Session = Depends(get_db),
):
    response = evaluate(payload)

    if experiment_id:
        experiment = crud.get_experiment(db, experiment_id)
        if not experiment:
            raise HTTPException(status_code=404, detail="Experimento não encontrado.")
        ocr_rows = crud.get_ocr_results_by_experiment(db, experiment_id)
        if not ocr_rows:
            raise HTTPException(
                status_code=400,
                detail="Nenhum resultado de OCR encontrado para este experimento.",
            )
        crud.create_evaluations(
            db,
            experiment_id=experiment_id,
            evaluations=response.evaluations,
            ocr_rows=ocr_rows,
        )

    return response
