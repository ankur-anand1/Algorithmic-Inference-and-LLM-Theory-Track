"""Day 4: the practice driver. It plays a workload against an engine like the judge does.

Rules from the brief (follow them exactly):

  Warmup (outside the timed region):
    two requests at time zero, both emit 3 tokens:
      prompt = [17] * 32   and   prompt = [21] * 160

  Timed replay:
    - Fresh engine state. torch.cuda.reset_peak_memory_stats() before the clock starts.
    - Start a host monotonic clock (time.perf_counter()).
    - Before each engine.step(): pass every request whose release time has passed,
      in scheduled time order, ties broken by fixture order. Pass each request once.
      Do not pass the "steady" field to the engine.
    - Pressure: requests with steady=True are released at 0. All others are held back.
      The trigger is the first moment any steady stream commits its 4th token.
      Their release time = trigger time + their arrival_ms offset.
    - emit(request_id, token_id) callback: record time.perf_counter() for every commit.
    - If no admitted or queued work remains, sleep until the next release.
    - Stop after the step that completes every request's token budget.
    - After the replay: peak MiB = torch.cuda.max_memory_allocated() / 2**20.
    - Enforce the contract: exactly output_tokens tokens per request, at most 8 commits
      per request per step, Python int token ids.

  Output of one replay (the format results/practice.json needs):
    {
      "peak_allocated_mib": float,
      "token_ids":            {request_id: [int, ...]},
      "scheduled_arrival_ms": {request_id: float},
      "commit_ms":            {request_id: [float, ...]},
    }
"""
from __future__ import annotations


def warmup(engine_factory) -> None:
    raise NotImplementedError("Day 4: implement warmup")


def replay(engine, requests: list[dict], workload: str) -> dict:
    """workload is "burst" or "pressure". requests come from kit/public-inputs.json."""
    raise NotImplementedError("Day 4: implement replay")
