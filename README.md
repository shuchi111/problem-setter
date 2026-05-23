# Silent Partitions

Div2 D / Div1 A. Count splits of the array into consecutive blocks where each block has OR equal to sum.

## Files

- `problem.md` statement
- `idea.md` how the problem was built
- `solution.md` editorial
- `solution.py` main solution
- `solution_bf.py` DFS brute force for small $n$
- `generator.py` random tests (`--verify` checks against brute force)
- `requirements.json` 2s, 256 MB
- `test_cases/` 8 tests
- `qwen/` three bad attempts that fail official tests

## Run

```bash
python solution.py < test_cases/1.in
python generator.py --n 20 --seed 1 --verify
```

## Qwen logs

Put your real share links in `qwen/conversations.md` after three runs on Qwen3-235B-A22B-2507 with thinking off.
