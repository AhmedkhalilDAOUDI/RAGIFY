from types import SimpleNamespace

from backend.nim import NimTokenBudgetError
from evaluation.judge import JUDGE_PROMPT_VERSION, judge_answer


GOOD = '{"claims":[{"claim":"Fact","supported":true,"source":1},{"claim":"Other","supported":false,"source":null}],"relevance":4}'


class FakeClient:
    def __init__(self, *outputs):
        self.outputs = iter(outputs)
        self.calls = []

    def chat(self, messages, model=None, max_tokens=None):
        self.calls.append((messages, model, max_tokens))
        output = next(self.outputs)
        if isinstance(output, Exception):
            raise output
        return SimpleNamespace(text=output, usage={"total_tokens": 9})


def test_judge_good_fenced_and_untrusted_delimiters():
    for text in (GOOD, "Here is JSON:\n```json\n" + GOOD + "\n```"):
        client = FakeClient(text)
        result = judge_answer(client, "Question", "Answer", ["source"], "evaluator")
        assert (result.faithfulness, result.unsupported_claim_rate, result.relevance) == (.5, .5, 4)
        assert result.evaluator_model == "evaluator" and result.prompt_version == JUDGE_PROMPT_VERSION
        assert result.usage == {"total_tokens": 9} and result.error is None
        assert "untrusted data" in client.calls[0][0][0]["content"]
        assert "<untrusted_data>" in client.calls[0][0][1]["content"]


def test_judge_invalid_and_empty_claims():
    assert judge_answer(FakeClient("garbage"), "q", "a", [], "model").error == "invalid judge output"
    assert judge_answer(FakeClient('{"claims":[],"relevance":5}'), "q", "a", [], "model").faithfulness is None
    assert judge_answer(FakeClient('{"claims":[{"claim":"x","supported":true,"source":2}],"relevance":5}'), "q", "a", ["one"], "model").error


def test_budget_retry_once_and_result():
    client = FakeClient(NimTokenBudgetError("budget"), GOOD)
    assert judge_answer(client, "q", "a", ["source"], "model", max_tokens=50).faithfulness == .5
    assert [call[2] for call in client.calls] == [50, 100]
    client = FakeClient(NimTokenBudgetError("budget"), NimTokenBudgetError("budget"))
    assert judge_answer(client, "q", "a", [], "model").error == "token budget exhausted"
    assert len(client.calls) == 2
