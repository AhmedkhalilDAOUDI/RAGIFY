import json

from evaluation.multihop_rag import Article, Query, article_markdown, doc_id, load, split


def test_split_is_stratified_disjoint_and_deterministic():
    qs = [Query(f"q{t[0]}{i:04d}", "?", "a", t, ()) for t in ("comparison_query", "inference_query", "null_query",
                                                               "temporal_query") for i in range(180)]
    s1, s2 = split(qs), split(qs)
    assert s1 == s2
    assert len(s1["dev"]) == 200 and len(s1["test_gen"]) == 400 and len(s1["dev"]) + len(s1["test"]) == len(qs)
    dev = {q.qid for q in s1["dev"]}
    assert dev.isdisjoint(q.qid for q in s1["test"]) and {q.qid for q in s1["test_gen"]} <= {q.qid for q in s1["test"]}
    for t in ("comparison_query", "null_query"):
        assert sum(q.type == t for q in s1["dev"]) == 50 and sum(q.type == t for q in s1["test_gen"]) == 100
    assert split(qs, seed=1)["dev"] != s1["dev"]


def test_article_rendering_and_doc_id_are_stable():
    a = Article("https://x/1", "Title", "The Verge", "2023-10-01T10:00:00+00:00", " Body text. ")
    md = article_markdown(a).decode()
    assert md.startswith("# Title\n\nSource: The Verge. Published: 2023-10-01T10:00:00+00:00.\n\nBody text.")
    assert doc_id(a) == doc_id(Article(*vars(a).values())) and len(doc_id(a)) == 64


def test_load_maps_evidence_urls_without_checksum(tmp_path):
    (tmp_path / "corpus.json").write_text(json.dumps([{"url": "u1", "title": "T", "source": "S", "published_at": "d",
                                                        "body": "b", "author": "", "category": ""}]))
    (tmp_path / "MultiHopRAG.json").write_text(json.dumps([{"query": "q?", "answer": "Yes", "question_type": "comparison_query",
                                                            "evidence_list": [{"url": "u1"}, {"url": "u1"}]}]))
    arts, qs = load(tmp_path, verify=False)
    assert arts[0].url == "u1" and qs[0].evidence_urls == ("u1",) and qs[0].qid == "q0000"
