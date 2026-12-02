"""Reference-answer and citation metrics."""

from collections import Counter
import re
import string

from .metrics import document_ranking


def normalize_answer(answer):
    """SQuAD normalization: lowercase, remove punctuation and English articles, collapse whitespace."""
    text = answer.lower().translate(str.maketrans("", "", string.punctuation))
    return " ".join(re.sub(r"\b(a|an|the)\b", " ", text).split())


def _yes_no(answer):
    normalized = normalize_answer(answer)
    return normalized if normalized in {"yes", "no"} else None


def exact_match(answer, reference):
    """1 if normalized answers match exactly, else 0; yes/no answers must match as a whole."""
    return int(normalize_answer(answer) == normalize_answer(reference))


def token_f1(answer, reference):
    """Token F1 = 2PR/(P+R) from normalized token multisets; both empty -> 1, one empty -> 0; yes/no requires exact match."""
    if _yes_no(answer) or _yes_no(reference):
        return float(exact_match(answer, reference))
    predicted, gold = normalize_answer(answer).split(), normalize_answer(reference).split()
    if not predicted or not gold:
        return float(predicted == gold)
    common = sum((Counter(predicted) & Counter(gold)).values())
    return 2 * common / (len(predicted) + len(gold))


def citation_precision(cited_chunks, gold_evidence, doc_key):
    """Distinct cited gold documents / distinct cited documents; no citations -> None. Chunk IDs map through doc_key."""
    cited = document_ranking(cited_chunks, doc_key)
    return len(set(cited) & set(gold_evidence)) / len(cited) if cited else None


def citation_recall(cited_chunks, gold_evidence, doc_key):
    """Distinct cited gold documents / gold document count; no gold evidence -> None. Chunk IDs map through doc_key."""
    gold = set(gold_evidence)
    return len(set(document_ranking(cited_chunks, doc_key)) & gold) / len(gold) if gold else None


def is_abstention(answer):
    """True when the stripped answer starts with the literal insufficient-evidence marker."""
    return answer.lstrip().startswith("INSUFFICIENT_EVIDENCE")
