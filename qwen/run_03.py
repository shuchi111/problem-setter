"""Wrong: Only checks adjacent pairs for bit conflicts."""

import sys

MOD = 10**9 + 7


def adjacent_ok(a: list[int], l: int, r: int) -> bool:
    """WRONG: Only checks if adjacent elements are disjoint."""
    for i in range(l, r):
        if a[i] & a[i + 1]:
            return False
    return True


def main() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    a = data[1:1 + n]

    dp = [0] * (n + 1)
    dp[0] = 1

    for i in range(1, n + 1):
        for j in range(i):
            # Bug: only checks adjacent pairs, not all pairs in segment
            if adjacent_ok(a, j, i - 1):
                dp[i] = (dp[i] + dp[j]) % MOD

    print(dp[n] % MOD)


if __name__ == "__main__":
    main()
