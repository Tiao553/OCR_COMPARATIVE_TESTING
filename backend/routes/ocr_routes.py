from enum import Enum
from typing import List
from fastapi import APIRouter, UploadFile, File, HTTPException, Query, Depends
from sqlalchemy.orm import Session
from ..services.ocr_service import run_ocr
from ..db.session import get_db
from ..db import crud


class EngineEnum(str, Enum):
    paddle = "paddle"
    easy = "easy"
    tesseract = "tesseract"
    deepseek = "deepseek"
    chandra = "chandra"


ALLOWED_CONTENT_TYPES = {
    "application/pdf",
    "image/png",
    "image/jpeg",
    "image/jpg",
    "text/plain",
    "application/msword",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
}


router = APIRouter()


@router.post(
    "",
    summary="Executa OCR em um arquivo",
    description="Upload de PDF/Imagem/TXT/DOC/DOCX e seleção de engines suportadas.",
    openapi_extra={
        "requestBody": {
            "content": {
                "multipart/form-data": {
                    "schema": {
                        "type": "object",
                        "properties": {
                            "file": {
                                "type": "string",
                                "format": "binary",
                                "description": "Arquivo para OCR (PDF, PNG, JPG/JPEG, TXT, DOC, DOCX).",
                            }
                        },
                        "required": ["file"],
                    }
                }
            }
        }
    },
)
async def ocr_endpoint(
    file: UploadFile = File(
        ...,
        description="Documento para OCR. Aceita PDF, PNG, JPG/JPEG, TXT, DOC, DOCX.",
    ),
    engines: List[EngineEnum] = Query(
        default=[EngineEnum.paddle, EngineEnum.tesseract],
        description="Lista de engines suportadas.",
    ),
    db: Session = Depends(get_db),
):
    if file.content_type and file.content_type not in ALLOWED_CONTENT_TYPES:
        raise HTTPException(
            status_code=400,
            detail=f"Tipo de arquivo '{file.content_type}' não suportado. "
            "Use PDF, PNG, JPG/JPEG, TXT, DOC ou DOCX.",
        )

    content = await file.read()
    try:
        engine_list = [e.value for e in engines]
        experiment = crud.create_experiment(
            db, engines=engine_list, params={"filename": file.filename}
        )
        results = run_ocr(content, file.filename, engines=engine_list)
        crud.create_ocr_results(db, experiment.id, results)
        return {
            "experiment_id": str(experiment.id),
            "results": [r.model_dump() for r in results],
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
