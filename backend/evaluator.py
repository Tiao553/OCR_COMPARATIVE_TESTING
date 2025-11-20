from typing import List


def levenshtein_distance(a: str, b: str) -> int:
    if a == b:
        return 0
    if len(a) == 0:
        return len(b)
    if len(b) == 0:
        return len(a)

    prev_row = list(range(len(b) + 1))
    for i, ca in enumerate(a, start=1):
        cur_row = [i]
        for j, cb in enumerate(b, start=1):
            insert_cost = cur_row[j - 1] + 1
            delete_cost = prev_row[j] + 1
            substitute_cost = prev_row[j - 1] + (ca != cb)
            cur_row.append(min(insert_cost, delete_cost, substitute_cost))
        prev_row = cur_row
    return prev_row[-1]


def compute_cer(reference: str, hypothesis: str) -> float | None:
    if not reference:
        return None if not hypothesis else 1.0
    dist = levenshtein_distance(reference, hypothesis)
    return dist / len(reference)


def compute_wer(reference: str, hypothesis: str) -> float | None:
    ref_tokens: List[str] = reference.split()
    hyp_tokens: List[str] = hypothesis.split()
    if not ref_tokens:
        return None if not hyp_tokens else 1.0

    # WER usa distância de edição em nível de tokens
    dist = levenshtein_distance(" ".join(ref_tokens), " ".join(hyp_tokens))
    return dist / len(ref_tokens)
