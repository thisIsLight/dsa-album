# 24 Bit Manipulation
Status: `new`

## Objectives
- **Objective 1: find the unpaired element** when all others appear in pairs (XOR).
- **Objective 2: represent and enumerate subsets** with masks.
- **Objective 3: test or count bits**: set bits, powers of two, bit counts per number.
- **Objective 4: do arithmetic without the operator**: addition with XOR and carry.

```
Bit manipulation
├── Obj 1: unpaired element      → XOR all, a ^ a = 0
├── Obj 2: subsets               → for mask in 0 .. 2^n − 1, bit i selects element i
├── Obj 3: bit tests / counts    → x & (x − 1) clears the lowest set bit
└── Obj 4: arithmetic            → sum = a ^ b, carry = (a & b) << 1, repeat
```

| # | Problem | Objective |
|---|---|---|
| 1 | Single Number (136) | 1 |
| 2 | Number of 1 Bits (191) | 3 |
| 3 | Counting Bits (338) | 3 |
| 4 | Sum of Two Integers (371) | 4 |
| 5 | Subsets (78), bitmask version | 2 |

## Triggers
- Single number appears once, others twice → XOR
- Subsets of a small set (n ≤ 20) → bitmask
- Power of two, count set bits, flip a bit → bit tricks

## Visual
```
x = 0b1100 (12)

x & 1<<2     → 0b0100   test bit 2 (nonzero → set)
x | 1<<0     → 0b1101   set bit 0
x & ~(1<<3)  → 0b0100   clear bit 3
x ^ 0b1010   → 0b0110   toggle bits
x & -x       → 0b0100   lowest set bit (4)

XOR facts: a^a=0, a^0=a, XOR is commutative → pairs cancel.
```

## Java template
```java
// Single number (all others appear twice)
int single = 0;
for (int x : nums) single ^= x;

// Bit tests and ops
boolean set = (x & (1 << i)) != 0;
x |= 1 << i;
x &= ~(1 << i);
x ^= 1 << i;
int lowest = x & -x;
boolean pow2 = x > 0 && (x & (x - 1)) == 0;
int bits = Integer.bitCount(x);

// Enumerate all subsets of a set of n elements
for (int mask = 0; mask < (1 << n); mask++) {
    for (int i = 0; i < n; i++)
        if ((mask & (1 << i)) != 0) { /* element i in subset */ }
}
```

## Complexity
Each bit operation O(1). Subset enumeration: O(2ⁿ · n).

## Pitfalls
- `1 << 31` is negative in `int`; use `1L << k` for k ≥ 31.
- Operator precedence: `==` binds tighter than `&`, so `x & 1 == 0` is a compile error in Java. Write `(x & 1) == 0`.
- `>>` is arithmetic (keeps sign); use `>>>` for unsigned shifts.

## Recall
<details><summary>Answer</summary>

Why does XOR-ing all numbers leave the single one out when every other value appears twice? Pairs cancel (a^a = 0), and 0 is the identity, leaving the unpaired value.
</details>
