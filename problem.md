# Crystal Resonance

You have $n$ crystals arranged in a line. Crystal $i$ vibrates at frequency $a_i$ (a non-negative integer).

Take a consecutive group of crystals. Its **resonance** is the bitwise OR of their frequencies. Its **total energy** is the sum of their values.

The group is **stable** if resonance equals total energy. Equivalently: no frequency bit is active in two different crystals of the group.

Split all $n$ crystals into consecutive groups (every crystal used exactly once, order preserved). The split is **valid** if every group is stable.

Count the number of valid splits, modulo $10^9 + 7$.

## Input

The first line contains $n$ ($1 \le n \le 2 \times 10^5$).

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

**Note:** Frequencies are powers of two, so no bit overlap. Every group is stable. Valid splits: `[1]|[2]|[4]`, `[1,2]|[4]`, `[1]|[2,4]`, `[1,2,4]`.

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

**Note:** Valid splits: `[3]|[1,2]|[3]` and `[3]|[1]|[2]|[3]`. The segment `[1,2]` is stable because 1 and 2 have no overlapping bits.

### Example 3

**Input**
```
5
7 1 2 4 8
```

**Output**
```
8
```

**Note:** Crystal with frequency 7 has bits 0, 1, 2 set, so it must be alone. The remaining crystals [1,2,4,8] have no overlapping bits.

### Example 4

**Input**
```
1
0
```

**Output**
```
1
```

**Note:** Zero frequency has no active bits, so it's stable with itself.

### Example 5

**Input**
```
6
1 1 1 1 1 1
```

**Output**
```
1
```

**Note:** All crystals have bit 0 active. No two adjacent crystals can be in the same group. Only split is each crystal separately: `[1]|[1]|[1]|[1]|[1]|[1]`.

## Constraints

- $1 \le n \le 2 \times 10^5$
- $0 \le a_i \le 10^9$
- Time limit: 2 seconds
- Memory limit: 256 MB
