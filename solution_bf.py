import sys

MOD = 10**9 + 7
BITS = 31


def is_silent(a: list[int], l: int, r: int) -> bool:
    cnt = [0] * BITS
    for i in range(l, r + 1):
        x = a[i]
        for b in range(BITS):
            if (x >> b) & 1:
                cnt[b] += 1
                if cnt[b] > 1:
                    return False
    return True


def solve(a: list[int]) -> int:
    n = len(a)

    def dfs(pos: int) -> int:
        if pos == n:
            return 1
        total = 0
        for end in range(pos, n):
            if is_silent(a, pos, end):
                total = (total + dfs(end + 1)) % MOD
        return total

    return dfs(pos=0)


def main() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    a = data[1 : 1 + n]
    print(solve(a))


if __name__ == "__main__":
    main()
