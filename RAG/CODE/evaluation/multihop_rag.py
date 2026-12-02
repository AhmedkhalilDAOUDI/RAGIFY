"""MultiHop-RAG loader, document rendering and the frozen query split (EXPERIMENTS/PROTOCOL.md)."""

from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import random

SPLIT_SEED = 20261202
DEV_PER_TYPE = 50
TEST_GEN_PER_TYPE = 100
FILES = {"corpus.json": "20b61b5ab84de84a927420c5d265b7ec8d859ae49980699958a787ade9e4d28f",
         "MultiHopRAG.json": "03cfb4926461f868684903aadc8024447bdda5bb3f6804741424cce338515bff"}


@dataclass(frozen=True)
class Article:
    url: str
    title: str
    source: str
    published_at: str
    body: str


@dataclass(frozen=True)
class Query:
    qid: str
    question: str
    answer: str
    type: str
    evidence_urls: tuple[str, ...]


def load(data_dir: str | Path, verify: bool = True) -> tuple[list[Article], list[Query]]:
    d = Path(data_dir)
    if verify:
        for name, digest in FILES.items():
            if hashlib.sha256((d / name).read_bytes()).hexdigest() != digest:
                raise ValueError(f"{name} does not match the recorded checksum (EXPERIMENTS/DATASETS.md)")
    corpus = json.loads((d / "corpus.json").read_text())
    raw = json.loads((d / "MultiHopRAG.json").read_text())
    articles = [Article(a["url"], a["title"], a["source"], a["published_at"], a["body"]) for a in corpus]
    queries = [Query(f"q{i:04d}", q["query"], q["answer"], q["question_type"],
                     tuple(dict.fromkeys(e["url"] for e in q["evidence_list"]))) for i, q in enumerate(raw)]
    return articles, queries


def article_markdown(a: Article) -> bytes:
    """The document as uploaded: title heading, source/date line, body (identical for every condition)."""
    return f"# {a.title}\n\nSource: {a.source}. Published: {a.published_at}.\n\n{a.body.strip()}\n".encode()


def article_filename(a: Article) -> str:
    return hashlib.sha1(a.url.encode()).hexdigest()[:16] + ".md"


def doc_id(a: Article) -> str:
    """RAGIFY's doc_id is the SHA-256 of the uploaded bytes."""
    return hashlib.sha256(article_markdown(a)).hexdigest()


def split(queries: list[Query], seed: int = SPLIT_SEED) -> dict[str, list[Query]]:
    """Stratified by type: dev (50/type), test (rest), test_gen (100/type drawn from test)."""
    rng = random.Random(seed)
    by_type: dict[str, list[Query]] = {}
    for q in queries:
        by_type.setdefault(q.type, []).append(q)
    dev, test, test_gen = [], [], []
    for t in sorted(by_type):
        items = sorted(by_type[t], key=lambda q: q.qid)
        rng.shuffle(items)
        dev += items[:DEV_PER_TYPE]
        rest = items[DEV_PER_TYPE:]
        test += rest
        test_gen += rest[:TEST_GEN_PER_TYPE]
    key = lambda q: q.qid
    return {"dev": sorted(dev, key=key), "test": sorted(test, key=key), "test_gen": sorted(test_gen, key=key)}
