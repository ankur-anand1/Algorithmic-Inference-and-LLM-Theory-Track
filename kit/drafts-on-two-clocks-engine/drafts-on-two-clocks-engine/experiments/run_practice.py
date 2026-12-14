"""The one command the README promises: writes results/practice.json.

Structure required by the brief:
{
  "environment": {"gpu": ..., "torch": ..., "transformers": ..., "target_revision": ...},
  "workloads": {
    "burst":    {"baseline": {"trials": [3 replays]}, "optimized": {...}, "ablation": {...}},
    "pressure": {"baseline": {"trials": [3 replays]}, "optimized": {...}, "ablation": {...}}
  }
}
Each replay record comes from driver.replay.replay().

Run: python experiments/run_practice.py --out results/practice.json
"""
TARGET = "Qwen/Qwen2.5-1.5B"
TARGET_REVISION = "8faed761d45a263340a0528343f099c05c9a4323"


def main() -> None:
    raise NotImplementedError("Day 6+: implement the practice run")


if __name__ == "__main__":
    main()
