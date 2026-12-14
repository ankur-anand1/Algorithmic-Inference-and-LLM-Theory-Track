import pytest

from driver.metrics import (burst_p95_ttft, exact_fraction, makespan_ms, p95_nearest_rank,
                            pressure_p95_worst_gap, ttft_ms, worst_gap_ms)


def test_p95_nearest_rank_counts():
    assert p95_nearest_rank(list(range(1, 13))[::-1]) == 12
    assert p95_nearest_rank([4, 1, 3, 2]) == 4
    assert p95_nearest_rank(list(range(1, 21))) == 19
    assert p95_nearest_rank([7.5]) == 7.5


def test_ttft():
    assert ttft_ms({"scheduled_arrival_ms": 80, "commit_ms": [130.5, 160.0]}) == pytest.approx(50.5)


def test_worst_gap():
    assert worst_gap_ms([10, 20, 55, 60]) == 35
    assert worst_gap_ms([10]) == 0.0


def _run():
    return {
        "a": {"scheduled_arrival_ms": 0, "commit_ms": [40, 50, 90], "token_ids": [1, 2, 3]},
        "b": {"scheduled_arrival_ms": 20, "commit_ms": [100, 105], "token_ids": [4, 5]},
    }


def test_makespan():
    assert makespan_ms(_run()) == 105


def test_burst_p95_ttft():
    assert burst_p95_ttft(_run()) == 80


def test_pressure_uses_only_steady_streams():
    assert pressure_p95_worst_gap(_run(), ["a"]) == 40


def test_exact_fraction():
    assert exact_fraction(_run(), {"a": [1, 2, 3], "b": [4, 6]}) == 0.5
