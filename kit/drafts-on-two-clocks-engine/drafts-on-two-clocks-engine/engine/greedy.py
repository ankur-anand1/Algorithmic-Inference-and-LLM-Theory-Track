"""Day 1-2: greedy decoding by hand.

Goal: understand prefill, decode and the KV cache before building any engine.
Run the checks with: python -m pytest -q tests/test_greedy.py
"""
from __future__ import annotations


def pick_token(logits_row) -> int:
    """Return the greedy token for one row of next-token logits.

    Rule from the brief: the largest logit wins; on a tie the LOWEST token id wins.
    Works for a Python list or a 1-D torch tensor. Return a Python int.

    Example: [0, 0, 4, 0, 0, 0, 4, 0] -> 2
    """
    raise NotImplementedError("Day 1: implement pick_token")


def tokens_from_logit_rows(rows, output_tokens: int, eos_id: int) -> list[int]:
    """Pick one token per row for the first `output_tokens` rows.

    EOS is an ordinary token in this benchmark: do NOT stop when you pick eos_id.
    This mirrors kit/drafts-on-two-clocks/adapter-canary.json.
    """
    raise NotImplementedError("Day 1: implement tokens_from_logit_rows")


def greedy_generate(model, prompt_ids: list[int], output_tokens: int,
                    chunk_size: int = 128, device: str = "cuda") -> list[int]:
    """Day 2: generate `output_tokens` greedy tokens for ONE request.

    Steps:
      1. Prefill: feed prompt_ids in chunks of `chunk_size` tokens. Keep the cache
         (past_key_values) between chunks.
      2. The first output token comes from the LAST position of the FINAL chunk's logits.
      3. Decode: feed that token alone, with the cache, to get the next token. Repeat.

    Hints:
      - Run under torch.inference_mode().
      - model(input_ids=..., past_key_values=cache, use_cache=True) returns .logits
        and .past_key_values.
      - Check your result against model.generate(..., do_sample=False) on a few prompts.
    """
    raise NotImplementedError("Day 2: implement greedy_generate")
