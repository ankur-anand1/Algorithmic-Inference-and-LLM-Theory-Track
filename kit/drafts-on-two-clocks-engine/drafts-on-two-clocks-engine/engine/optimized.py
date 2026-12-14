"""Day 9+: your engine with ONE mechanism that can be switched off for the ablation.

Fill this in after 21 Dec, when your measurements have chosen the mechanism.
Write here, in one or two lines, what the mechanism is and which clock it targets:

    MECHANISM: (to decide on 21 Dec)

mechanism_on=True  -> "optimized" variant
mechanism_on=False -> "ablation" variant (same engine, mechanism disabled or replaced)

Keep counters (for example: prefill chunks per step, decode batch size, queue length)
with timestamps. Judges ask you to explain one decision using one of them.
"""
from __future__ import annotations

from engine.baseline import BaselineEngine


class OptimizedEngine(BaselineEngine):
    def __init__(self, context, mechanism_on: bool = True):
        super().__init__(context)
        self.mechanism_on = mechanism_on
        self.counters: list[dict] = []
