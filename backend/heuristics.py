from typing import Dict


def basic_length_coverage(reference: str, hypothesis: str) -> Dict[str, float]:
    ref_len = len(reference)
    hyp_len = len(hypothesis)
    if ref_len == 0:
        return {"coverage": 1.0 if hyp_len == 0 else 0.0}
    coverage = hyp_len / ref_len
    return {"coverage": round(coverage, 3)}
