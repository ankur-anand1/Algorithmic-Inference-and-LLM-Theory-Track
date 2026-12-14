"""Day 5: the correct answer for every request.

The official oracle runs each request ALONE with 128-token prefill chunks and greedy
argmax (lowest id wins a tie), and always produces exactly output_tokens tokens.
Use engine.greedy.greedy_generate with chunk_size=128.

Cache the result per workload in results/oracle-<workload>.json so you compute it once.
"""
from __future__ import annotations


def oracle_tokens(model, requests: list[dict], device: str = "cuda") -> dict[str, list[int]]:
    """Return {request_id: [token ids]} for every request."""
    raise NotImplementedError("Day 5: implement the oracle")
