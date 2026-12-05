"""Aggregate raw run records into the protocol's tables (no API calls).

    python -m evaluation.report --data <dataset dir> --index <index dir with doc_map.json> --run <run dir>

Writes <run>/results.json and <run>/results.md. Metrics, CIs and tests follow EXPERIMENTS/PROTOCOL.md.
"""

import argparse
from hashlib import sha256
import json
from pathlib import Path

from evaluation.answers import citation_precision, citation_recall, normalize_answer, token_f1
from evaluation.metrics import (average_precision, hit_rate_at_k, ndcg_at_k, precision_at_k, recall_at_k,
                                reciprocal_rank)
from evaluation.multihop_rag import load, split
from evaluation.stats import bootstrap_ci, holm_bonferroni, mean, paired_bootstrap_diff, paired_randomization_test

KS = (1, 2, 4, 8, 16)
SEED = 20261202
# Pre-registered comparisons (protocol): (a, b) tests mean(a - b).
RETRIEVAL_TESTS = [("graphrag", "hybrid_rerank"), ("hybrid_rerank", "hybrid"), ("hybrid", "dense"), ("hybrid", "sparse")]
PRIMARY_RETRIEVAL = ("recall@8", "ndcg@8")
GROUNDED_CONDITIONS = ("dense", "sparse", "hybrid", "hybrid_rerank", "graphrag")


def answer_correct(answer: str, gold: str) -> int:
    """1 if the normalized gold answer occurs as a token sequence in the normalized answer.
    Yes/no gold answers compare with the first yes/no word of the answer."""
    a, g = normalize_answer(answer).split(), normalize_answer(gold).split()
    if g in (["yes"], ["no"]):
        first = next((w for w in a if w in ("yes", "no")), None)
        return int(first == g[0])
    return int(bool(g) and any(a[i:i + len(g)] == g for i in range(len(a) - len(g) + 1)))


# Answers the generator writes when it produced nothing for a technical reason (generation.generate); records from
# runs made before the explicit "failure" field are recognised by these exact sentences.
_TECHNICAL_TEXTS = {"The model's answer exceeded the token budget.": "token_budget",
                    "The model response could not be completed.": "stream_error"}


def technical_failure(rec) -> str | None:
    """The reason a generation record holds no real answer (provider or budget failure), else None."""
    if rec.get("failure"):
        return rec["failure"]
    if (rec.get("usage") or {}).get("error"):
        return rec["usage"]["error"]
    text = (rec.get("answer") or "").strip()
    head, _, rest = text.partition(" ")
    return _TECHNICAL_TEXTS.get(rest.strip()) if head == "INSUFFICIENT_EVIDENCE" else None


def _doc_ranking(ranked, doc_map):
    urls, seen = [], set()
    for _, doc_id, _ in ranked:
        url = doc_map.get(doc_id, doc_id)
        if url not in seen:
            urls.append(url)
            seen.add(url)
    return urls


def retrieval_metrics(rec, gold: set, doc_map) -> dict:
    ranking = _doc_ranking(rec["ranked"], doc_map)
    m = {"mrr": reciprocal_rank(ranking, gold), "map": average_precision(ranking, gold)}
    for k in KS:
        m[f"recall@{k}"] = recall_at_k(ranking, gold, k)
        m[f"precision@{k}"] = precision_at_k(ranking, gold, k)
        m[f"hit@{k}"] = hit_rate_at_k(ranking, gold, k)
        m[f"ndcg@{k}"] = ndcg_at_k(ranking, gold, k)
    t = rec.get("timings_s", {})
    m["latency_retrieval_s"] = t.get("retrieval_total")
    m["latency_inference_s"] = sum(t.get(s, 0) for s in ("embed_query", "rerank")) if t else None
    return m


def generation_metrics(rec, q, doc_map) -> dict:
    gold = {u for u in q.evidence_urls}
    cited = [doc_map.get(d, d) for d in rec.get("cited_docs", []) if d]
    null = q.type == "null_query"
    no_sources = rec.get("mode") == "llm_only"  # nothing to cite: citation metrics are undefined, not 0
    usage = rec.get("usage") or {}
    failure = technical_failure(rec)
    # A technical failure is a failed answer: never an abstention, never correct.
    abstained = 0 if failure else int(bool(rec.get("insufficient")))
    m = {
        "accuracy": None if null else (0 if failure else answer_correct(rec["answer"], q.answer)),
        "token_f1": None if null else (0.0 if failure else token_f1(rec["answer"], q.answer)),
        "abstained": abstained,
        "correct_abstention": abstained if null else None,
        "false_abstention": None if null else abstained,
        "citation_precision": None if null or no_sources else citation_precision(cited, gold, lambda u: u),
        "citation_recall": None if null or no_sources else citation_recall(cited, gold, lambda u: u),
        "citation_coverage": None if no_sources else rec.get("coverage"),
        "total_tokens": usage.get("total_tokens"),
        "reasoning_tokens": usage.get("reasoning_tokens"),
        "latency_total_s": (rec.get("timings_s") or {}).get("total"),
        "latency_generation_s": (rec.get("timings_s") or {}).get("generation"),
        "token_budget_failure": int(failure == "token_budget"),
        "technical_failure": int(bool(failure)),
    }
    return m


def summarize(per_query: dict[str, dict[str, dict]], metric_names, tests, primary, types: dict[str, str]):
    """per_query[mode][qid] -> metrics. Returns overall/by-type summaries and paired tests."""
    out = {"overall": {}, "by_type": {}, "tests": {}}
    for mode, rows in per_query.items():
        out["overall"][mode] = {}
        for name in metric_names:
            vals = [r.get(name) for r in rows.values()]
            mu, n = mean(vals)
            ci = bootstrap_ci([v for v in vals if v is not None], seed=SEED) if n else None
            out["overall"][mode][name] = {"mean": mu, "n": n, "ci95": ci}
        for t in sorted(set(types.values())):
            out["by_type"].setdefault(t, {})[mode] = {
                name: mean([r.get(name) for qid, r in rows.items() if types[qid] == t])[0] for name in metric_names}
    for name in primary:
        pvals, detail = {}, {}
        for a, b in tests:
            if (b == "llm_only" and name != "accuracy") or a not in per_query or b not in per_query:
                continue
            common = sorted(set(per_query[a]) & set(per_query[b]))
            xa = [per_query[a][q].get(name) for q in common]
            xb = [per_query[b][q].get(name) for q in common]
            key = f"{a} - {b}"
            p = paired_randomization_test(xa, xb, seed=SEED)
            diffs = [x - y for x, y in zip(xa, xb) if x is not None and y is not None]
            detail[key] = {"mean_diff": sum(diffs) / len(diffs) if diffs else None,
                           "diff_ci95": paired_bootstrap_diff(xa, xb, seed=SEED), "p": p,
                           "n_pairs": sum(x is not None and y is not None for x, y in zip(xa, xb))}
            if p is not None:
                pvals[key] = p
        for key, adj in holm_bonferroni(pvals).items():
            detail[key]["p_holm"] = adj
        out["tests"][name] = detail
    return out


def _fmt(x, digits=3):
    return "-" if x is None else (f"{x:.{digits}f}" if isinstance(x, float) else str(x))


def to_markdown(cfg, summary, metric_names) -> str:
    modes = list(summary["overall"])
    lines = [f"# Results: {cfg.get('kind')} / {cfg.get('split')}", "",
             f"Commit `{cfg.get('commit')}` · models {json.dumps(cfg.get('models'))} · top_k {cfg.get('top_k')} · "
             f"started {cfg.get('started')}", "", "| Metric | " + " | ".join(modes) + " |",
             "|---|" + "---|" * len(modes)]
    for name in metric_names:
        cells = []
        for m in modes:
            s = summary["overall"][m][name]
            ci = s["ci95"]
            cells.append(f"{_fmt(s['mean'])}" + (f" [{_fmt(ci[0])}, {_fmt(ci[1])}]" if ci else "") + f" (n={s['n']})")
        lines.append(f"| {name} | " + " | ".join(cells) + " |")
    for name, tests in summary["tests"].items():
        lines += ["", f"## Paired tests: {name}", "", "| Comparison | mean diff [95% CI] | p | p (Holm) | pairs |",
                  "|---|---|---|---|---|"]
        for key, d in tests.items():
            ci = d["diff_ci95"] or (None, None)
            ci_s = f"{_fmt(d['mean_diff'])} [{_fmt(ci[0])}, {_fmt(ci[1])}]"
            lines.append(f"| {key} | {ci_s} | {_fmt(d['p'], 4)} | {_fmt(d.get('p_holm'), 4)} | {d['n_pairs']} |")
    lines += ["", "## By question type (means)", ""]
    for t, by_mode in summary["by_type"].items():
        lines += [f"### {t}", "", "| Metric | " + " | ".join(by_mode) + " |", "|---|" + "---|" * len(by_mode)]
        for name in metric_names[:8]:
            lines.append(f"| {name} | " + " | ".join(_fmt(by_mode[m][name]) for m in by_mode) + " |")
        lines.append("")
    return "\n".join(lines) + "\n"


def final_outcomes(records: list[dict]) -> tuple[list[dict], int]:
    """One record per (qid, mode): a success beats any error; otherwise the latest attempt.
    Returns (final records, number of earlier failed attempts superseded by a retry)."""
    final: dict[tuple, dict] = {}
    for r in records:
        key = (r["qid"], r["mode"])
        prev = final.get(key)
        if prev is None or "error" in prev or "error" not in r:
            final[key] = r
    superseded = sum("error" in r for r in records) - sum("error" in r for r in final.values())
    return list(final.values()), superseded


def select_grounded_condition(dev_rows: dict, expected_qids: set[str]) -> dict:
    """Rank the frozen answerable development split; never look at test answers."""
    if not expected_qids:
        raise ValueError("development selection needs answerable development queries")
    scores = {}
    for mode in GROUNDED_CONDITIONS:
        rows = dev_rows.get(mode, {})
        if set(rows) != expected_qids:
            raise ValueError(f"development selection requires complete paired coverage for {mode}")
        scores[mode] = {metric: sum(rows[q][metric] for q in sorted(expected_qids)) / len(expected_qids)
                        for metric in PRIMARY_RETRIEVAL}
    winner = max(GROUNDED_CONDITIONS, key=lambda m: (scores[m]["recall@8"], scores[m]["ndcg@8"],
                                                     -GROUNDED_CONDITIONS.index(m)))
    return {"selected": winner, "criteria": ["recall@8", "ndcg@8", "simpler condition first"],
            "queries": len(expected_qids), "means": scores}


def frozen_dev_selection(dev_path: Path, generation_cfg: dict, queries, doc_map: dict) -> dict:
    """Select from a separate development retrieval run with matching controls."""
    config_bytes = (dev_path / "config.json").read_bytes()
    raw_bytes = (dev_path / "raw.jsonl").read_bytes()
    dev = json.loads(config_bytes)
    if dev.get("kind") != "retrieval" or dev.get("split") != "dev" or dev.get("top_k") != 8:
        raise ValueError("selection run must be dev retrieval at top_k=8")
    for key in ("dataset", "models", "pipeline", "candidates", "index_dir", "graph"):
        if key not in dev or key not in generation_cfg or dev[key] != generation_cfg[key]:
            raise ValueError(f"development and generation runs disagree on {key}")
    qmap = {q.qid: q for q in split(queries)["dev"] if q.evidence_urls}
    records, _ = final_outcomes([json.loads(line) for line in raw_bytes.splitlines() if line.strip()])
    if any(r.get("qid") not in qmap or r.get("mode") not in GROUNDED_CONDITIONS for r in records):
        raise ValueError("development selection contains records outside the answerable development split or modes")
    rows = {}
    for r in records:
        if "error" not in r:
            rows.setdefault(r["mode"], {})[r["qid"]] = retrieval_metrics(r, set(qmap[r["qid"]].evidence_urls), doc_map)
    selection = select_grounded_condition(rows, set(qmap))
    selection["development_config_sha256"] = sha256(config_bytes).hexdigest()
    selection["development_raw_sha256"] = sha256(raw_bytes).hexdigest()
    return selection


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--index", required=True)
    ap.add_argument("--run", required=True)
    ap.add_argument("--dev-retrieval-run", type=Path, help="complete matching dev retrieval run for the C1 contrast")
    args = ap.parse_args(argv)
    run = Path(args.run)
    cfg = json.loads((run / "config.json").read_text())
    doc_map = json.loads((Path(args.index) / "doc_map.json").read_text())
    _, queries = load(args.data)
    qmap = {q.qid: q for q in queries}
    selection = None
    if args.dev_retrieval_run:
        if cfg.get("kind") != "generation" or cfg.get("split") != "test_gen":
            ap.error("--dev-retrieval-run is only for held-out test_gen generation reports")
        try:
            selection = frozen_dev_selection(args.dev_retrieval_run, cfg, queries, doc_map)
        except (ValueError, OSError, KeyError) as exc:
            ap.error(f"cannot freeze grounded selection: {exc}")
    attempts = [json.loads(line) for line in (run / "raw.jsonl").read_text().splitlines()]
    records, retried = final_outcomes(attempts)
    errors = [r for r in records if "error" in r]
    per_query: dict[str, dict[str, dict]] = {}
    for r in records:
        if "error" in r:
            continue
        q = qmap[r["qid"]]
        if cfg["kind"] == "retrieval":
            m = retrieval_metrics(r, set(q.evidence_urls), doc_map)
        else:
            m = generation_metrics(r, q, doc_map)
        per_query.setdefault(r["mode"], {})[r["qid"]] = m
    if cfg["kind"] == "retrieval":
        ks = [k for k in KS if k <= cfg["top_k"] and k != 8]  # never report a cutoff deeper than the ranking
        names = ["recall@8", "ndcg@8", "mrr", "hit@8", "precision@8", "map"] + \
                [f"recall@{k}" for k in ks] + [f"ndcg@{k}" for k in ks] + \
                ["latency_retrieval_s", "latency_inference_s"]
        tests, primary = RETRIEVAL_TESTS, PRIMARY_RETRIEVAL
    else:
        names = ["accuracy", "token_f1", "citation_precision", "citation_recall", "correct_abstention",
                 "false_abstention", "citation_coverage", "technical_failure", "token_budget_failure", "latency_total_s",
                 "latency_generation_s", "total_tokens", "reasoning_tokens"]
        tests = list(RETRIEVAL_TESTS)
        if selection is not None:
            tests.append((selection["selected"], "llm_only"))
        primary = ("accuracy", "citation_recall")
    types = {qid: qmap[qid].type for rows in per_query.values() for qid in rows}
    summary = summarize(per_query, names, tests, primary, types)
    if cfg["kind"] == "generation":
        summary["c1_selection"] = selection or {"status": "not_run", "reason": "no approved frozen development retrieval run"}
    summary["errors"] = {"count": len(errors), "by_mode": {m: sum(e["mode"] == m for e in errors)
                                                           for m in {e["mode"] for e in errors}},
                         "failed_attempts_retried": retried}
    (run / "results.json").write_text(json.dumps({"config": cfg, "summary": summary}, indent=1, default=str))
    c1_note = (f"\nC1 contrast: {summary['c1_selection']}\n" if cfg["kind"] == "generation" else "")
    (run / "results.md").write_text(to_markdown(cfg, summary, names) + c1_note +
                                    f"\nErrors: {summary['errors']}\n")
    print((run / "results.md").read_text()[:3000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
