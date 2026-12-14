"""Judge adapter. The judge imports this file and calls make_engine."""
from __future__ import annotations

from typing import Callable, Literal, Protocol, TypedDict


class Request(TypedDict):
    request_id: str
    arrival_ms: float
    prompt_ids: list[int]
    output_tokens: int


class Engine(Protocol):
    def step(self, arrivals: list[Request], emit: Callable[[str, int], None]) -> None: ...


def make_engine(context, variant: Literal["optimized", "ablation"]) -> Engine:
    """Return a fresh engine with empty queue and KV state.

    context.target      Qwen2ForCausalLM, FP16, eval mode, on CUDA (do not change weights)
    context.device      "cuda"
    context.eos_id      EOS token id (ordinary token here: always emit the full budget)
    context.max_active  8
    """
    from engine.optimized import OptimizedEngine

    if variant == "optimized":
        return OptimizedEngine(context, mechanism_on=True)
    if variant == "ablation":
        return OptimizedEngine(context, mechanism_on=False)
    raise ValueError(f"unknown variant {variant!r}")
