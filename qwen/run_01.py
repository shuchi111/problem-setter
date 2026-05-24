import sys

def solve() -> None:
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    n = int(input_data[0])
    a = list(map(int, input_data[1:]))
    
    MOD = 10**9 + 7
    
    # dp[i] = number of valid splits for prefix of length i
    dp = [0] * (n + 1)
    # pref[i] = sum(dp[0]...dp[i]) modulo MOD
    pref = [0] * (n + 1)
    
    dp[0] = 1
    pref[0] = 1
    
    # last_pos[b] stores the 1-based index of the most recent crystal with bit b set
    last_pos = [0] * 30
    # L is the leftmost 1-based index such that a[L-1...i-1] is stable
    L = 1
    
    for i in range(1, n + 1):
        val = a[i-1]
        
        # Update L based on bit conflicts with previous crystals
        b = 0
        temp = val
        while temp > 0:
            if temp & 1:
                if last_pos[b] >= L:
                    L = last_pos[b] + 1
                last_pos[b] = i
            temp >>= 1
            b += 1
            
        # dp[i] = sum(dp[L-1 ... i-1])
        # Using prefix sums: pref[i-1] - pref[L-2]
        low_idx = L - 2
        current_dp = pref[i-1]
        if low_idx >= 0:
            current_dp -= pref[low_idx]
            
        dp[i] = current_dp % MOD
        pref[i] = (pref[i-1] + dp[i]) % MOD
        
    print(dp[n])

if __name__ == '__main__':
    solve()