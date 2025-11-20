from typing import List, Dict, Any
from ..models import (
    EvaluationRequest,
    EvaluationResponse,
    EvaluationResponseItem,
    EvaluationMetrics,
)
from ..evaluator import compute_cer, compute_wer, levenshtein_distance
from ..heuristics import basic_length_coverage


def evaluate(request: EvaluationRequest) -> EvaluationResponse:
    reference = request.reference or ""
    evaluations: List[EvaluationResponseItem] = []
    for result in request.results:
        hypothesis = result.text or ""
        cer = compute_cer(reference, hypothesis)
        wer = compute_wer(reference, hypothesis)
        lev = levenshtein_distance(reference, hypothesis)

        heuristic_details: Dict[str, Any] = basic_length_coverage(reference, hypothesis)
        evaluations.append(
            EvaluationResponseItem(
                engine=result.engine,
                metrics=EvaluationMetrics(
                    cer=None if cer is None else round(cer, 4),
                    wer=None if wer is None else round(wer, 4),
                    levenshtein=lev,
                    ref_length=len(reference),
                    hyp_length=len(hypothesis),
                ),
                details=heuristic_details,
            )
        )

    return EvaluationResponse(evaluations=evaluations)
