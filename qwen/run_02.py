#!/usr/bin/env python3
"""Wrong: greedy longest silent prefix."""

import sys

MOD = 10**9 + 7
BITS = 31


def longest_silent_prefix(a: list[int], start: int) -> int:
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
    a = data[1 : 1 + n]
    ans = 0
    pos = 0
    while pos < n:
        end = longest_silent_prefix(a, pos)
        if end < pos:
            print(0)
            return
        pos = end + 1
        ans += 1
    print(1 if ans else 0)  # bug: outputs 1 if greedy succeeds, not partition count


if __name__ == "__main__":
    main()
