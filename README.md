# Crystal Resonance

Div2 D / Div1 B. Count ways to partition crystals into consecutive groups where resonance equals total energy (bitwise OR equals sum).

## Files

- `problem.md` - Complete problem statement
- `idea.md` - How the problem was developed and refined
- `solution.md` - Editorial with O(n × 31) algorithm explanation
- `solution.py` - Optimal O(n) solution
- `solution_bf.py` - Brute force for testing small cases
- `generator.py` - Test case generator (`--verify` checks against solution)
- `requirements.json` - Time limit: 2s, Memory: 256 MB
- `test_cases/` - 8 comprehensive test cases
- `qwen/` - Three Qwen attempts that all fail on test cases

## Problem Summary

Count the number of valid partitions of an array into consecutive groups where the bitwise OR equals the sum for each group. This happens when no bit appears twice in any group.

**Constraints:** n ≤ 2×10^5, time limit 2 seconds

**Key Insight:** Valid partition positions form a contiguous range, enabling O(n) solution using bit position tracking.

## Running

```bash
# Test the solution
python solution.py < test_cases/1.in

# Generate random tests with verification
python generator.py --n 20 --seed 1 --verify

# Test Qwen attempts (should all fail)
python qwen/run_01.py < test_cases/6.in  # O(n²) - correct but too slow
python qwen/run_02.py < test_cases/2.in  # Greedy - wrong answer
python qwen/run_03.py < test_cases/8.in  # Adjacent-only - wrong answer
```

## Qwen Runs

Three attempts were made using Qwen3-235B-A22B-2507 with thinking disabled:

1. **run_01.py**: O(n²) DP approach - gives correct output but times out on large n
2. **run_02.py**: Greedy longest prefix - gives wrong answer (3 vs expected 2)
3. **run_03.py**: Adjacent-only check - gives wrong answer (16384 vs expected 48)

All three approaches fail as expected for different reasons.

Share links and detailed results are documented in `qwen/conversations.md`.
