"""Owner-scoped graph explorer HTTP contract."""

import threading

from fastapi.testclient import TestClient

from backend.api import create_app
from backend.api.auth import InMemoryUserStore
from backend.api.settings import ApiSettings
from pipeline.service import RagPipeline
from tests.test_api import account


class FakeGraph:
    def __init__(self):
        self.data = {}
        self.calls = []

    def overview(self, owner, limit=150):
        self.calls.append(("overview", owner, limit, threading.get_ident()))
        return self.data.get(owner, {"nodes": [], "edges": [], "stats": {
            "entities": 0, "relations": 0, "truncated": False}})

    def entity(self, owner, ekey):
        self.calls.append(("entity", owner, ekey, threading.get_ident()))
        return self.data.get(owner, {}).get("entity") if ekey == "alice|person" else None


def test_graph_routes_owner_auth_validation_and_threadpool():
    graph = FakeGraph()
    app = create_app(RagPipeline(None, None, graph=graph), InMemoryUserStore(), ApiSettings(allow_registration=True))

    @app.get("/loop-thread")
    async def loop_thread():
        return {"id": threading.get_ident()}

    with TestClient(app) as client:
        alice, a = account(client)
        bob, b = account(client, "bob")
        graph.data[alice] = {
            "nodes": [{"id": "alice|person", "name": "Alice", "type": "PERSON", "degree": 3, "mentions": 2}],
            "edges": [], "stats": {"entities": 2, "relations": 1, "truncated": True},
            "entity": {"id": "alice|person", "name": "Alice", "type": "PERSON", "description": "engineer",
                       "neighbours": [], "passages": []},
        }
        loop_id = client.get("/loop-thread").json()["id"]
        assert client.get("/api/graph").status_code == 401
        assert client.get("/api/graph/entities/alice%7Cperson").status_code == 401
        assert client.get("/api/graph?limit=0", headers=a).status_code == 422
        assert client.get("/api/graph?limit=501", headers=a).status_code == 422
        assert client.get("/api/graph?limit=1", headers=a).json()["nodes"][0]["id"] == "alice|person"
        assert graph.calls[-1][:3] == ("overview", alice, 1)
        assert graph.calls[-1][3] != loop_id
        assert client.get("/api/graph", headers=b).json()["nodes"] == []
        assert graph.calls[-1][1:3] == (bob, 150)
        missing = client.get("/api/graph/entities/alice%7Cperson", headers=b)
        assert missing.status_code == 404 and missing.json() == {"detail": "Entity not found."}
        assert client.get("/api/graph/entities/alice%7Cperson", headers=a).json()["id"] == "alice|person"
        assert graph.calls[-1][3] != loop_id


def test_graph_routes_without_index_return_409():
    client = TestClient(create_app(RagPipeline(None, None), InMemoryUserStore(), ApiSettings(allow_registration=True)))
    _, headers = account(client)
    assert client.get("/api/graph", headers=headers).status_code == 409
    assert client.get("/api/graph/entities/anything", headers=headers).status_code == 409
