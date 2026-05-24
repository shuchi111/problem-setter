#!/usr/bin/env python3
"""Crystal Resonance - O(n * 31) solution."""

import sys

MOD = 10**9 + 7
BITS = 31


def solve(a: list[int]) -> int:
    """Count valid stable partitions."""
    n = len(a)
    if n == 0:
        return 1

    dp = [0] * (n + 1)
    dp[0] = 1

    # last[b] = most recent position where bit b appeared
    last = [-1] * BITS

    # Current range of valid j values: [ptr, R]
    R = -1  # rightmost valid j
    ptr = 0  # leftmost valid j we're tracking
    current_sum = 0  # sum of dp[j] for j in [ptr, R]

    for i in range(1, n + 1):
        val = a[i - 1]
        new_R = i - 1  # minimum: segment just [i, i]

        # Update new_R based on bit conflicts
        for b in range(BITS):
            if (val >> b) & 1:
                if last[b] != -1:
                    new_R = min(new_R, last[b])
                last[b] = i - 1

        # Remove positions that are no longer valid
        while ptr <= R and ptr > new_R:
            current_sum = (current_sum - dp[ptr]) % MOD
            ptr += 1

        # Add position i-1 if it's valid
        if new_R >= i - 1:
            current_sum = (current_sum + dp[i - 1]) % MOD

        R = new_R
        dp[i] = current_sum

    return dp[n] % MOD


def main() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    a = data[1:1 + n]
    print(solve(a))


if __name__ == "__main__":
    main()
