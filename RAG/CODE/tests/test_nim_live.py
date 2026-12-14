"""Live checks against the hosted inference service. Opt-in only: they cost hosted inference.

Run: (set -a; . ../../.env; set +a; RAGIFY_LIVE_NIM=1 scripts/test.sh tests/test_nim_live.py)
(credentials come from the environment; nothing is printed or stored)
"""

import os

import pytest

from backend.nim.client import NimClient
from backend.nim.config import NimSettings

pytestmark = pytest.mark.skipif(os.environ.get("RAGIFY_LIVE_NIM") != "1" or not os.environ.get("NVIDIA_API_KEY"),
                                reason="live inference checks are opt-in (RAGIFY_LIVE_NIM=1 and NVIDIA_API_KEY)")


@pytest.fixture(scope="module")
def nim():
    client = NimClient(NimSettings.from_env())
    yield client
    client.close()


def test_embedding_query_and_passage_share_a_dimension(nim):
    q, = nim.embed(["What is the retention period?"], "query")
    p, = nim.embed(["Records are kept for ten years."], "passage")
    assert len(q) == len(p) > 0


def test_reranker_prefers_the_relevant_passage(nim):
    order = nim.rerank("How long are records kept?", ["The canteen opens at noon.", "Records are kept for ten years."])
    assert order[0][0] == 1


def test_chat_answers_briefly(nim):
    result = nim.chat([{"role": "user", "content": "Reply with the single word: ready"}], max_tokens=8)
    assert "ready" in result.text.casefold()


def test_chat_stream_yields_text(nim):
    assert "".join(nim.chat_stream([{"role": "user", "content": "Say ok"}], max_tokens=4)).strip()
