# Drafts on Two Clocks — inference engine

IICPC Winter AI Hackathon 2026 · Algorithmic Inference & LLM Theory track.

An inference engine for Qwen2.5-1.5B (FP16) on one Colab T4 that improves two clocks:
time to first token for new requests (Burst) and the worst pause between tokens for
running streams (Streaming Pressure), while keeping every token equal to the target's
greedy output.

## Layout

```text
README.md                 this file
submission.py             judge adapter: make_engine(context, variant)
requirements.txt          extra dependencies (empty: the pinned kit environment is enough)
report.pdf                hand-typed report (added on 27-28 Dec)

engine/
  greedy.py               Day 2: your own greedy loop with a KV cache
  baseline.py             Day 5: reference target-only engine (FIFO, 128-token chunks)
  optimized.py            Day 9+: your mechanism, with an on/off switch for the ablation

driver/
  replay.py               Day 4: practice driver (clock, arrivals, Pressure trigger, timestamps)
  metrics.py              Day 6: p95 nearest rank, TTFT, worst gap, makespan
  oracle.py               Day 5: runs each request alone to get the correct tokens

experiments/
  profile_costs.py        Day 3: time decode and prefill forwards on the T4
  run_practice.py         Day 6+: one command that writes results/practice.json

tests/                    run with: python -m pytest -q
notebooks/workplace.ipynb Colab notebook: setup, tests, experiments
notes/                    your daily notes in your own words (they become the report)
kit/                      the official participant kit (do not edit)
results/                  practice.json and raw runs
```

## Setup on Colab (T4)

1. Runtime -> Change runtime type -> **T4 GPU**.
2. Open `notebooks/workplace.ipynb` and run the cells in order. They:
   - put this repo in `/content/drafts-on-two-clocks-engine`
   - run `kit/drafts-on-two-clocks/benchmark/setup_t4.py`
   - create `kit/public-inputs.json`
   - run the tests

## Reproduce the practice results

```bash
python experiments/run_practice.py --out results/practice.json
```

(This command works once `experiments/run_practice.py` is implemented.)

## Design

Written on 22 Dec, after the mechanism is chosen: one engine step, KV cache ownership,
why outputs stay exact, and the main files.
