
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

    # prefix_sum[i] = sum(dp[0] + ... + dp[i])
    prefix_sum = [0] * (n + 1)
    prefix_sum[0] = 1

    # last[b] = most recent position where bit b appeared
    last = [-1] * BITS
    L = 0  # leftmost valid position

    for i in range(1, n + 1):
        val = a[i - 1]

        # Update L based on bit conflicts
        for b in range(BITS):
            if (val >> b) & 1:
                if last[b] >= L:
                    L = last[b] + 1
                last[b] = i - 1

        # dp[i] = sum(dp[L] + ... + dp[i-1])
        # Using prefix sums: sum(dp[L..i-1]) = prefix_sum[i-1] - prefix_sum[L-1]
        if L == 0:
            dp[i] = prefix_sum[i - 1]
        else:
            dp[i] = (prefix_sum[i - 1] - prefix_sum[L - 1]) % MOD

        prefix_sum[i] = (prefix_sum[i - 1] + dp[i]) % MOD

    return dp[n] % MOD


def main() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    a = data[1:1 + n]
    print(solve(a))


if __name__ == "__main__":
    main()
