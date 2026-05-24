"""Wrong: Greedy approach - always takes longest possible stable prefix."""

import sys

MOD = 10**9 + 7
BITS = 31


def longest_stable_prefix(a: list[int], start: int) -> int:
    """Find longest stable prefix starting at position start."""
    cnt = [0] * BITS
    best = start

    for end in range(start, len(a)):
        x = a[end]
        bad = False
        for b in range(BITS):
            if (x >> b) & 1:
                cnt[b] += 1
                if cnt[b] > 1:
                    bad = True
        if bad:
            break
        best = end

    return best


def main() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    a = data[1:1 + n]

    # Greedy: always take longest possible prefix
    count = 0
    pos = 0

    while pos < n:
        end = longest_stable_prefix(a, pos)
        if end < pos:
            print(0)
            return
        pos = end + 1
        count += 1

    # Wrong: returns count of groups instead of partition count
    print(count % MOD)


if __name__ == "__main__":
    main()
