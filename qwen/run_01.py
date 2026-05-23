#!/usr/bin/env python3
"""Wrong: counts silent subarrays, not partitions."""

import sys

MOD = 10**9 + 7
BITS = 31


def main() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    a = data[1 : 1 + n]
    cnt = [0] * BITS
    left = 0
    ans = 0
    for right in range(n):
        x = a[right]
        for b in range(BITS):
            if (x >> b) & 1:
                cnt[b] += 1
        while left <= right and any(c > 1 for c in cnt):
            y = a[left]
            for b in range(BITS):
                if (y >> b) & 1:
                    cnt[b] -= 1
            left += 1
        ans += right - left + 1
    print(ans % MOD)


if __name__ == "__main__":
    main()
