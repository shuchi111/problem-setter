#!/usr/bin/env python3
"""Random test generator for Silent Partitions."""

import argparse
import random
import subprocess
import sys
from pathlib import Path


def gen_case(n: int, max_val: int, mode: str, seed: int) -> str:
    rng = random.Random(seed)
    if mode == "powers":
        pool = [1 << b for b in range(20)]
        arr = [rng.choice(pool) for _ in range(n)]
    elif mode == "overlap":
        arr = [rng.randint(1, 255), rng.randint(1, 255)] * ((n + 1) // 2)
        arr = arr[:n]
    elif mode == "zeros":
        arr = [0 if rng.random() < 0.4 else rng.randint(0, max_val) for _ in range(n)]
    else:
        arr = [rng.randint(0, max_val) for _ in range(n)]
    return f"{n}\n" + " ".join(map(str, arr)) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=30)
    parser.add_argument("--max-val", type=int, default=10**6)
    parser.add_argument("--mode", choices=["random", "powers", "overlap", "zeros"], default="random")
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()

    inp = gen_case(args.n, args.max_val, args.mode, args.seed)
    sys.stdout.write(inp)

    if args.verify:
        root = Path(__file__).resolve().parent
        fast = subprocess.run(
            [sys.executable, str(root / "solution.py")],
            input=inp,
            text=True,
            capture_output=True,
            check=True,
        )
        slow = subprocess.run(
            [sys.executable, str(root / "solution_bf.py")],
            input=inp,
            text=True,
            capture_output=True,
            check=True,
        )
        if fast.stdout.strip() != slow.stdout.strip():
            raise SystemExit(f"mismatch fast={fast.stdout.strip()} slow={slow.stdout.strip()}")
        print(fast.stdout.strip(), file=sys.stderr)


if __name__ == "__main__":
    main()
