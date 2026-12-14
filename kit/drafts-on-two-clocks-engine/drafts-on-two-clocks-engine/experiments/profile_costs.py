"""Day 3: measure what each kind of forward costs on the T4.

Produce two tables (median of 20 runs each, torch.cuda.synchronize() around each timing):
  1. decode forward time for batch sizes 1, 2, 4, 8
  2. prefill chunk time for 32, 64, 128, 256, 512 tokens

Save them to results/profile-costs.json and copy the key numbers into notes/.
Run: python experiments/profile_costs.py
"""


def main() -> None:
    raise NotImplementedError("Day 3: implement the cost profile")


if __name__ == "__main__":
    main()
