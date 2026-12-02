from retrieval.indexing import IndexingSettings, index_document, make_ocr


class FakeNim:
    def __init__(self):
        self.embed_calls, self.ocr_calls = [], 0

    def embed(self, texts, input_type):
        self.embed_calls.append((len(texts), input_type))
        return [[1.0, 0.0] for _ in texts]

    def ocr(self, png, mime):
        self.ocr_calls += 1
        return [("world", 0.9, [{"x": 0.6, "y": 0.1}]), ("hello", 0.9, [{"x": 0.1, "y": 0.1}]),
                ("line2", 0.9, [{"x": 0.1, "y": 0.5}])]


class FakeStore:
    embedding_model = "fake-embed"

    def __init__(self):
        self.docs = {}

    def find_document(self, owner, sha):
        for (o, _), (doc, _, _, cfg) in self.docs.items():
            if o == owner and doc.sha256 == sha:
                return {"doc_id": doc.doc_id, "title": doc.title, "pages": len(doc.pages), "config": cfg}
        return None

    def chunk_ids(self, owner, doc_id):
        return [c.chunk_id for c in self.docs[(owner, doc_id)][1]]

    def upsert_document(self, owner, doc, chunks, vectors, config):
        assert len(chunks) == len(vectors)
        self.docs[(owner, doc.doc_id)] = (doc, chunks, vectors, config)


TEXT = ("# Intro\n\nRAGIFY indexes documents. " * 40 + "\n\n# Retrieval\n\n" + "BM25 and dense search. " * 40).encode()


def test_index_document_embeds_passages_stores_and_updates_owner_bm25():
    nim, store, bm25 = FakeNim(), FakeStore(), {}
    r = index_document(TEXT, "doc.md", "alice", store, nim, bm25, IndexingSettings("structure", 400, 50))
    assert not r.duplicate and r.chunks > 2
    assert sum(n for n, _ in nim.embed_calls) == r.chunks and {t for _, t in nim.embed_calls} == {"passage"}
    (doc, chunks, _, cfg), = store.docs.values()
    assert all(c.section_path for c in chunks) and cfg["strategy"] == "structure"
    assert bm25["alice"].search("dense search", 3)[0].id in {c.chunk_id for c in chunks}
    assert set(r.timings_s) >= {"parse", "chunk", "embed", "store", "total"}


def test_bm25_is_partitioned_by_owner():
    nim, store, bm25 = FakeNim(), FakeStore(), {}
    index_document(TEXT, "doc.md", "alice", store, nim, bm25)
    index_document(b"Completely different words about payroll.", "b.txt", "bob", store, nim, bm25)
    assert bm25["bob"].search("dense search", 5) == []
    alice_ids = {c.chunk_id for (o, _), (_, cs, _, _) in store.docs.items() if o == "alice" for c in cs}
    assert {h.id for h in bm25["alice"].search("dense search", 5)} <= alice_ids


def test_duplicate_detected_before_parsing_or_ocr():
    import io
    from PIL import Image
    buf = io.BytesIO()
    Image.new("RGB", (200, 100), "white").save(buf, format="PDF")
    scanned = buf.getvalue()
    nim, store = FakeNim(), FakeStore()
    index_document(scanned, "scan.pdf", "alice", store, nim)
    assert nim.ocr_calls == 1
    r = index_document(scanned, "scan-copy.pdf", "alice", store, nim)
    assert r.duplicate and nim.ocr_calls == 1
    assert not index_document(scanned, "scan.pdf", "bob", store, nim).duplicate


def test_changed_settings_reindex_and_replace_bm25_entries():
    nim, store, bm25 = FakeNim(), FakeStore(), {}
    first = index_document(TEXT, "doc.md", "alice", store, nim, bm25, IndexingSettings("structure", 400, 50))
    old = set(store.chunk_ids("alice", first.doc_id))
    second = index_document(TEXT, "doc.md", "alice", store, nim, bm25, IndexingSettings("fixed", 300, 0))
    assert not second.duplicate
    new = set(store.chunk_ids("alice", second.doc_id))
    assert old.isdisjoint(new)
    assert not any(cid in bm25["alice"] for cid in old) and all(cid in bm25["alice"] for cid in new)


def test_ocr_adapter_reading_order():
    assert make_ocr(FakeNim())(b"png") == "hello world line2"
