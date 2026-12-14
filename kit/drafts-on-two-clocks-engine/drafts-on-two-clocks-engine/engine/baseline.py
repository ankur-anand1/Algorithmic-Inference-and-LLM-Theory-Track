"""Day 5: the reference target-only engine, exactly as the brief describes it.

Every later number is compared against this engine, so copy the rules exactly:

  - Admit requests FIFO, at most context.max_active (8) active; queue the rest.
  - Each step(arrivals, emit):
      1. Add new arrivals to the queue; admit while fewer than 8 are active.
      2. For each request that is already decoding, in admission order:
         one decode forward (one request per forward), emit the new token.
      3. Then run ONE 128-token prefill chunk for the OLDEST request still in prefill.
         If that was its final chunk, emit the first token from that chunk's logits.
  - Each request emits exactly output_tokens tokens. EOS does not end a request.
  - Call emit(request_id, int(token)) as soon as the token is on the host
    (after .item() / .tolist()).
  - Keep making progress when arrivals is empty.
  - A finished request frees its slot and its KV cache.
"""
from __future__ import annotations


class BaselineEngine:
    def __init__(self, context):
        self.model = context.target
        self.device = context.device
        self.eos_id = context.eos_id
        self.max_active = context.max_active
        self.chunk_size = 128
        # TODO: queue, active list, per-request state (prompt, position, cache, tokens emitted)

    def step(self, arrivals, emit) -> None:
        raise NotImplementedError("Day 5: implement the baseline step")
