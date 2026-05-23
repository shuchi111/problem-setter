# Solution: Silent Partitions

## Silent segments

For non-negative integers, OR of a set is always at most the sum. Equality happens exactly when no bit appears in two different numbers.

So $[l, r]$ is silent iff bits are disjoint inside that segment.

## DP

$\text{dp}[i]$ = number of valid splits for the first $i$ elements. $\text{dp}[0] = 1$.

Last block is $[j+1, i]$ for some $j < i$ with that segment silent:

$$\text{dp}[i] = \sum_{\substack{0 \le j < i \\ [j+1,i]\ \text{silent}}} \text{dp}[j]$$

Answer is $\text{dp}[n]$.

## Listing all silent segments

Fix right end $r$. Walk $l$ from $r$ down to $0$. Keep `cnt[b]` = how many values in $[l, r]$ have bit $b$.

When you add $a_l$ and some `cnt[b]` becomes 2, stop. Any $l' < l$ only adds more overlap, so no more valid left borders for this $r$.

Otherwise append $l$ to `starts[r]`.

Total work $O(n^2 \cdot B)$ with $B = 31$.

## Code outline

1. Build `starts[r]` for every $r$.
2. For $i = 1 \ldots n$, add $\text{dp}[j]$ to $\text{dp}[i]$ for every $j \in \text{starts}[i-1]$.
3. Print $\text{dp}[n] \bmod 10^9+7$.

## Complexity

Time: $O(n^2 \cdot B)$, $B \le 31$.

Space: $O(n)$ for DP plus lists of transitions (worst case $O(n^2)$ entries, still fine for $n = 5000$).

## Wrong solutions we see

| Bug | What goes wrong |
|-----|-----------------|
| Count subarrays | Example `1 2 4`: answer 6 instead of 4 |
| Greedy longest silent prefix | Misses splits with short first blocks |
| Only adjacent pairs disjoint | `6 1 4`: neighbors OK, but $6 \land 4 \ne 0$ |
| Brute force all $2^{n-1}$ partitions | TLE on $n = 5000$ |

## Not the same as

LC 898 (distinct subarray ORs), LC 3878 (OR hits an element in the subarray). Subarray-only version of this idea is strictly easier (no DP).
