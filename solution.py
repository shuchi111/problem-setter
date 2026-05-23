import sys

MOD = 10**9 + 7
BITS = 31


def silent_starts(a: list[int]) -> list[list[int]]:
    """starts[r] = all l such that segment a[l..r] is silent (inclusive, 0-indexed)."""
    n = len(a)
    starts: list[list[int]] = [[] for _ in range(n)]
    for r in range(n):
        cnt = [0] * BITS
        for l in range(r, -1, -1):
            bad = False
            x = a[l]
            for b in range(BITS):
                if (x >> b) & 1:
                    cnt[b] += 1
                    if cnt[b] > 1:
                        bad = True
                        break
            if bad:
                break
            starts[r].append(l)
    return starts


def solve(a: list[int]) -> int:
    n = len(a)
    if n == 0:
        return 1
    starts = silent_starts(a)
    dp = [0] * (n + 1)
    dp[0] = 1
    for i in range(1, n + 1):
        r = i - 1
        for l in starts[r]:
            dp[i] = (dp[i] + dp[l]) % MOD
    return dp[n]


def main() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    a = data[1 : 1 + n]
    print(solve(a))


if __name__ == "__main__":
    main()
