# 09 Math, bits and modular arithmetic
Status: `new`

## Objectives
- **Objective 1: use integer division and modulo** correctly for negatives.
- **Objective 2: use bit operations** for masks, powers of two and counting.
- **Objective 3: do modular arithmetic** without overflow.

```
Math
├── Obj 1: division   → / truncates toward zero, % keeps the sign of the left side
├── Obj 2: bits       → 1 << k, n & (n-1), math/bits.OnesCount
└── Obj 3: modular    → const MOD = 1_000_000_007, int64 is enough for a*b
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Pow(x, n) (50), fast power | 3 |
| 2 | Single Number (136), XOR | 2 |
| 3 | Number of 1 Bits (191) | 2 |

## Triggers
- Division of negatives → expect truncation toward zero
- Subset or mask problems → bit operations
- Modular counting → `const MOD` and `% MOD` after each step

## Visual
```
-7 / 2  → -3     (truncates toward zero)
-7 % 2  → -1     (sign follows the left operand)
(1e9+6) * (1e9+6) ≈ 1e18 < 9.2e18 (max int64): safe
```

## Code template
```go
import (
    "math"
    "math/bits"
)

const MOD = 1_000_000_007
x := (a * b) % MOD             // a, b < MOD: product fits in int64

bit := (n >> k) & 1            // bit k of n
clearLowest := n & (n - 1)     // remove the lowest set bit
ones := bits.OnesCount(uint(n))
low := bits.TrailingZeros(uint(n))

big := math.MaxInt             // largest int on this platform
small := math.MinInt

// Fast power
func pow(base, exp int) int {
    res := 1
    for exp > 0 {
        if exp&1 == 1 {
            res = res * base % MOD
        }
        base = base * base % MOD
        exp >>= 1
    }
    return res
}
```

## Complexity
| Operation | Time |
|---|---|
| arithmetic and bit ops | O(1) |
| `bits.OnesCount` | O(1) (hardware instruction) |
| fast power | O(log exp) |

## Pitfalls
- Integer overflow wraps silently in Go. Nothing panics. Keep values under `math.MaxInt64` or use `MOD` after each step.
- Shifts need an unsigned or non-negative shift count. `1 << k` with k negative panics at run time.
- `math.Abs` works on float64 only. For ints, write `if x < 0 { x = -x }`.
- `min` and `max` are built-in in Go 1.21 and later; older judges need your own helper.

## Recall
Why is `a * b % MOD` safe in Go with int64, but not in JavaScript with plain numbers?

<details><summary>Answer</summary>

With both operands below 1e9+7, the product is under about 1e18, which fits in int64 (max about 9.2e18). JavaScript numbers are doubles and only exact up to 2^53 (about 9e15), so the same product loses precision there and needs BigInt.
</details>
