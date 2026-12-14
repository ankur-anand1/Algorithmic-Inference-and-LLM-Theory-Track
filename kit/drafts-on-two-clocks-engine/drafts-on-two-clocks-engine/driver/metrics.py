"""Day 6: the metrics the judge uses. Check with: python -m pytest -q tests/test_metrics.py

All times are milliseconds from the start of one replay.
`run` below means one replay's records, keyed by request id:
    run[request_id] = {"scheduled_arrival_ms": float, "commit_ms": [float, ...], "token_ids": [int, ...]}
"""
from __future__ import annotations


def p95_nearest_rank(values: list[float]) -> float:
    """Sort the values; return the one at one-based index ceil(0.95 * n).

    n = 12 -> 12th value, n = 4 -> 4th value, n = 20 -> 19th value.
    """
    raise NotImplementedError


def ttft_ms(record: dict) -> float:
    """First commit time minus scheduled arrival time."""
    raise NotImplementedError


def worst_gap_ms(commit_ms: list[float]) -> float:
    """Largest difference between consecutive commit times (0.0 if fewer than 2 tokens)."""
    raise NotImplementedError


def makespan_ms(run: dict) -> float:
    """Final commit time across all requests minus the earliest scheduled arrival."""
    raise NotImplementedError


def burst_p95_ttft(run: dict) -> float:
    """Benchmark A: nearest-rank p95 of TTFT across every request."""
    raise NotImplementedError


def pressure_p95_worst_gap(run: dict, steady_ids: list[str]) -> float:
    """Benchmark B: worst gap of each steady stream, then nearest-rank p95 of those maxima."""
    raise NotImplementedError


def exact_fraction(run: dict, oracle: dict[str, list[int]]) -> float:
    """Fraction of requests whose full token list equals the oracle's list."""
    raise NotImplementedError
