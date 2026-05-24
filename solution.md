# Solution: Crystal Resonance

## Stable groups

For non-negative integers, OR is always at most the sum. Equality happens exactly when no bit appears in two different numbers.

So $[l, r]$ is stable iff bits are disjoint inside that segment.

## Dynamic Programming

$\text{dp}[i]$ = number of valid splits for the first $i$ elements. $\text{dp}[0] = 1$.

Last group is $[j+1, i]$ for some $j < i$ with that segment stable:

$$\text{dp}[i] = \sum_{\substack{0 \le j < i \\ [j+1,i]\ \text{stable}}} \text{dp}[j]$$

Answer is $\text{dp}[n]$.

## Efficient computation for $n \le 2 \times 10^5$

The key insight is that for position $i$, the valid $j$ values form a contiguous range $[0, R_i]$.

**Why contiguous?**
If $[j+1, i]$ is stable and $j' < j$, then $[j'+1, i]$ contains $[j+1, i]$. Since $[j+1, i]$ has disjoint bits, the prefix $[j'+1, j]$ can only add more potential conflicts. The critical observation is that bits are consumed left-to-right.

More precisely: define $L_i$ as the leftmost position such that all positions $j \ge L_i$ have valid $[j+1, i]$. Then all $j \in [0, R_i]$ are valid.

**Computing $R_i$ efficiently:**

For each bit $b$, maintain $\text{last}[b]$ = most recent position where bit $b$ appeared.

When processing position $i$ with value $a_i$:
- For each bit $b$ set in $a_i$: all starting positions $j$ where $j < \text{last}[b]$ are now invalid (the segment would include two occurrences of bit $b$)
- Update $R_i = \min(R_{i-1}, \min(\text{last}[b] - 1 \text{ for all } b \text{ in } a_i))$
- Update each $\text{last}[b] = i$

**Maintaining the running sum:**

Let $\text{sum}[i] = \sum_{j=0}^{R_i} \text{dp}[j]$ be the sum of all valid $\text{dp}[j]$ values.

To update $\text{sum}[i]$ from $\text{sum}[i-1]$:
1. Subtract $\text{dp}[j]$ for all $j$ that became invalid ($R_{i-1} > R_i$)
2. Add $\text{dp}[i-1]$ (newly available)
3. $\text{dp}[i] = \text{sum}[i]$

The subtraction step requires removing positions that fell out of range. We maintain a pointer $\text{ptr}$ to the first valid position and subtract as needed.

## Algorithm

```
dp[0] = 1
last[b] = -1 for all bits 0-30
R = -1 (no positions valid yet)
sum = 0
ptr = 0

for i = 1 to n:
    new_R = i - 1  # minimum: just position i-1

    for each bit b in a[i-1]:
        new_R = min(new_R, last[b])
        last[b] = i - 1

    # Remove positions that are no longer valid
    while ptr <= R and ptr > new_R:
        sum = (sum - dp[ptr]) mod MOD
        ptr++

    # Add position i-1 if valid
    if new_R >= i - 1:
        sum = (sum + dp[i-1]) mod MOD

    R = new_R
    dp[i] = sum
```

## Complexity

Time: $O(n \times 31)$ - we iterate through bits of each element.

Space: $O(n)$ for the DP array.

## Correctness Proof

We prove by induction that $\text{dp}[i]$ counts valid splits for prefix $a[0..i-1]$.

**Base case:** $\text{dp}[0] = 1$ counts the empty split. Correct.

**Inductive step:** Assume $\text{dp}[j]$ is correct for all $j < i$. We show $\text{dp}[i]$ is correct.

For $\text{dp}[i]$, we sum $\text{dp}[j]$ for all $j$ where segment $[j+1, i]$ is stable.

**Claim:** The set $\{j : [j+1, i]\ \text{stable}\}$ equals $\{j : 0 \le j \le R_i\}$.

*Proof:*
- ($\Rightarrow$) If $[j+1, i]$ is stable, then $j \ge L_i$ where $L_i$ is the minimum valid starting position. By contiguity, all $j' \le j$ are also valid.
- ($\Leftarrow$) By construction of $R_i$, all $j \le R_i$ have $[j+1, i]$ stable.

The algorithm maintains $\text{sum} = \sum_{j=\text{ptr}}^{R} \text{dp}[j]$ by:
1. Subtracting $\text{dp}[j]$ when $j$ becomes invalid ($j > R_{\text{new}}$)
2. Adding $\text{dp}[i-1]$ when it becomes available

Thus $\text{dp}[i] = \text{sum}$ counts exactly the valid splits.

## Wrong solutions we see

| Bug | What goes wrong |
|-----|-----------------|
| $O(n^2)$ DP | TLE on $n = 2 \times 10^5$ |
| Greedy longest stable prefix | Misses splits with short first groups |
| Only check adjacent pairs | `[6, 1, 4]`: neighbors OK but $6 \land 4 \ne 0$ |
| Brute force all $2^{n-1}$ splits | Exponential time |
| Not handling $a_i = 0$ | Zero has no bits but is valid |
| Integer overflow | Need modulo $10^9 + 7$ |

## Not the same as

- LC 898: Counting distinct subarray ORs (no DP)
- LC 3878: OR equals an element in subarray (different condition)
- CF problems with "silent partitions" or "shards" (different story)
