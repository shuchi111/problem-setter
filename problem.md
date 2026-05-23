# Silent Partitions

You have $n$ shards in a row. Shard $i$ has pattern $a_i$ (non-negative integer).

Take a consecutive group of shards. Its **interference** is the bitwise OR of their patterns. Its **volume** is the sum of their values.

The group is **silent** if interference equals volume. Equivalently: no bit is set in two different shards of the group.

Split all $n$ shards into consecutive groups (every shard used once, order kept). The split is **valid** if every group is silent.

Count valid splits modulo $10^9 + 7$.

## Input

The first line contains $n$ ($1 \le n \le 5000$).

The second line contains $a_1, a_2, \ldots, a_n$ ($0 \le a_i \le 10^9$).

## Output

One integer: the number of valid splits, modulo $10^9 + 7$.

## Examples

### Example 1

**Input**
```
3
1 2 4
```

**Output**
```
4
```

**Note:** Bits never overlap, so every group is silent. Valid splits: `[1]|[2]|[4]`, `[1,2]|[4]`, `[1]|[2,4]`, `[1,2,4]`.

### Example 2

**Input**
```
4
3 1 2 3
```

**Output**
```
2
```

**Note:** Only `[3]|[1,2]|[3]` and `[3]|[1]|[2]|[3]` work. The whole array is not silent: $3 \mid 1 \mid 2 \mid 3 = 3$, but $1 + 2 + 3 = 6$.

### Example 3

**Input**
```
5
6 1 4 1 6
```

**Output**
```
8
```

## Constraints

- $1 \le n \le 5000$
- $0 \le a_i \le 10^9$
- Time limit: 2 seconds
- Memory limit: 256 MB
