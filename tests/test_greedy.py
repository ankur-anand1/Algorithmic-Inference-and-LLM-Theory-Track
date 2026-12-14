import json
from pathlib import Path

from engine.greedy import pick_token, tokens_from_logit_rows

CANARY = Path(__file__).resolve().parents[1] / "kit" / "drafts-on-two-clocks" / "adapter-canary.json"


def test_pick_token_simple():
    assert pick_token([0, 0, 0, 0, 0, 3, 0, 0]) == 5


def test_pick_token_tie_takes_lowest_id():
    assert pick_token([0, 0, 4, 0, 0, 0, 4, 0]) == 2


def test_pick_token_returns_python_int():
    assert type(pick_token([1, 9, 3])) is int


def test_canary_keeps_going_after_eos():
    canary = json.loads(CANARY.read_text())
    got = tokens_from_logit_rows(canary["next_token_logits"],
                                 canary["request"]["output_tokens"],
                                 canary["eos_id"])
    assert got == canary["expected_token_ids"]
