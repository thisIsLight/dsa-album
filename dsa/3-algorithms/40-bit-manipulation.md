# 40 Bit Manipulation
Status: `new`
Tags: bits
Group: Bits and math
Book ref: ch. 10.1–10.4

## Objectives
- **Objective 1: find the unpaired element** when all others appear in pairs (XOR).
- **Objective 2: represent and enumerate subsets** with bitmasks.
- **Objective 3: test or count bits**: set and clear bits, powers of two, popcount.
- **Objective 4: arithmetic without `+`**: addition with XOR and carry.

| # | Problem | Objective |
|---|---|---|
| 1 | Single Number (136) | 1 |
| 2 | Number of 1 Bits (191) | 3 |
| 3 | Counting Bits (338) | 3 |
| 4 | Sum of Two Integers (371) | 4 |
| 5 | Subsets (78), bitmask version | 2 |

## Idea
A number is a row of bits, and each bit is a yes-or-no flag. Bitwise operators work on all bits at once. XOR cancels equal pairs, so pairs disappear. A mask of n bits names one subset of n items, so all subsets are the numbers 0 to 2ⁿ−1.

## Real-life usage
- Permission flags: read, write, and execute stored in one integer.
- Network addresses: subnet masks decide which bits identify the network.
- Compact sets: a set of up to 64 small categories stored in one `long`.
- Error detection: XOR checksums and parity bits in data transmission.

## Why it works
XOR has three facts: `a ^ a = 0`, `a ^ 0 = a`, and it is commutative and associative. So XOR of a list where each value appears twice reduces to the one value that appears once. Bit tests work because `1 << i` is a mask with only bit `i` set, and `&` with it isolates that bit.

## Limits
- Shift distances must be less than the width (32 or 64). `1 << 32` in Java is `1`, not zero.
- `1 << 31` is negative in `int`. Use `1L << k` for large k.
- Bitmask subset enumeration is only practical for n up to about 20.

## Complexity
| Operation | Cost |
|---|---|
| Single bit op | O(1) |
| Enumerate subsets | O(2ⁿ · n) |
| Popcount | O(1) with hardware support |

## Implementation
```java
// Single number: every other value appears twice
static int singleNumber(int[] nums) {
    int x = 0;
    for (int v : nums) x ^= v;
    return x;
}

// Common bit operations
static boolean bitIsSet(int x, int i) { return (x & (1 << i)) != 0; }
static int setBit(int x, int i)       { return x | (1 << i); }
static int clearBit(int x, int i)     { return x & ~(1 << i); }
static int toggleBit(int x, int i)    { return x ^ (1 << i); }
static boolean isPowerOfTwo(int x)    { return x > 0 && (x & (x - 1)) == 0; }

// Enumerate all subsets of n elements, mask bit i = element i chosen
static void allSubsets(int[] items) {
    int n = items.length;
    for (int mask = 0; mask < (1 << n); mask++) {
        List<Integer> chosen = new ArrayList<>();
        for (int i = 0; i < n; i++)
            if ((mask & (1 << i)) != 0) chosen.add(items[i]);
        // use chosen
    }
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Two numbers appear once | XOR all, split by a differing bit | Single Number III |
| Bitmask DP | state is a subset mask | assignment and travelling-salesman style problems |
| Sum over subsets | per-bit prefix over masks | counting over all submasks |
| Gray code | `i ^ (i >> 1)` | sequences that change one bit at a time |

## Pitfalls
- Operator precedence: in Java, `x & 1 == 0` does not compile. Write `(x & 1) == 0`.
- `>>` keeps the sign bit; use `>>>` for unsigned shifts.
- `1 << k` with k ≥ 32 is `1 << (k mod 32)` in Java. Use `1L << k` for long masks.

## Recall
<details><summary>Answer</summary>

Why does XOR of all values leave the single one when every other value appears twice? Equal pairs cancel (`a ^ a = 0`) and zero is the identity, so only the unpaired value remains.
</details>
