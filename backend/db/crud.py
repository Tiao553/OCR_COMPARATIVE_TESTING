from typing import List, Sequence, Optional
from sqlalchemy.orm import Session

from . import models
from ..models import OCRResult, EvaluationResponseItem


def create_experiment(db: Session, engines: List[str], params: dict | None = None) -> models.Experiment:
    exp = models.Experiment(engines=",".join(engines), params=params or {})
    db.add(exp)
    db.commit()
    db.refresh(exp)
    return exp


def create_ocr_results(db: Session, experiment_id, ocr_results: List[OCRResult]) -> Sequence[models.OCRResult]:
    rows = []
    for r in ocr_results:
        row = models.OCRResult(
            experiment_id=experiment_id,
            engine=r.engine,
            text=r.text,
            confidence=str(r.confidence) if r.confidence is not None else None,
            meta=r.meta,
        )
        db.add(row)
        rows.append(row)
    db.commit()
    for row in rows:
        db.refresh(row)
    return rows


def create_evaluations(
    db: Session,
    experiment_id,
    evaluations: List[EvaluationResponseItem],
    ocr_rows: Sequence[models.OCRResult],
):
    eval_rows = []
    # mapa engine -> row para associar
    engine_to_row = {row.engine: row for row in ocr_rows}
    for ev in evaluations:
        ocr_row = engine_to_row.get(ev.engine)
        if not ocr_row:
            continue
        row = models.EvaluationResult(
            experiment_id=experiment_id,
            ocr_result_id=ocr_row.id,
            metrics=ev.metrics.model_dump(),
            details=ev.details,
        )
        db.add(row)
        eval_rows.append(row)
    db.commit()
    for row in eval_rows:
        db.refresh(row)
    return eval_rows


def get_experiment(db: Session, experiment_id) -> Optional[models.Experiment]:
    return db.get(models.Experiment, experiment_id)


def get_ocr_results_by_experiment(db: Session, experiment_id) -> List[models.OCRResult]:
    return (
        db.query(models.OCRResult)
        .filter(models.OCRResult.experiment_id == experiment_id)
        .all()
    )
