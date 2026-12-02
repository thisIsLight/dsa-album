# 09 Numbers, bit operations and BigInt
Status: `new`

## Objectives
- **Objective 1: divide and round** correctly for negatives.
- **Objective 2: use bit operations** for masks and powers of two.
- **Objective 3: avoid precision loss** with modular products and large values.

```
Numbers
├── Obj 1: division      → Math.trunc(a / b), % keeps the sign of a
├── Obj 2: bits          → 1 << k, n & (n - 1), n >>> 0 for unsigned
└── Obj 3: large values  → BigInt when a product can pass 2^53
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Pow(x, n) (50), fast power | 3 |
| 2 | Single Number (136), XOR | 2 |
| 3 | Number of 1 Bits (191) | 2 |

## Triggers
- Integer division of negatives → `Math.trunc`, not `Math.floor` by mistake
- Subset or mask problems → bit operations
- Modular arithmetic with large products → BigInt or a safe mulmod

## Visual
```
safe integers:  -(2^53 - 1) .. 2^53 - 1  (Number.MAX_SAFE_INTEGER)
(1e9 + 7) * (1e9 + 7) ≈ 1e18 > 9e15 → precision lost as a number
BigInt: 10n ** 18n exact
```

## Code template
```js
const q = Math.trunc(-7 / 2);        // -3 (truncates toward zero)
const r = -7 % 2;                    // -1 (sign follows the dividend)

const bit = (n >> k) & 1;            // bit k of n
const lowest = n & -n;               // lowest set bit
const clearLowest = n & (n - 1);     // remove lowest set bit

// Modular product with BigInt when operands are near 1e9
const MOD = 1000000007n;
const mul = (a, b) => (a * b) % MOD;  // convert inputs with BigInt(x)

// Fast power with a loop
function pow(base, exp) {
  let res = 1, b = base;
  while (exp > 0) {
    if (exp & 1) res *= b;
    b *= b;
    exp >>= 1;
  }
  return res;
}
```

## Complexity
| Operation | Time |
|---|---|
| arithmetic and bit ops on numbers | O(1) |
| BigInt multiply | O(digits^2) in theory, fast for interview sizes |
| fast power | O(log exp) |

## Pitfalls
- Bit operators work on 32-bit signed integers. `1 << 31` is negative. Use `>>> 0` to read unsigned.
- `(a * b) % MOD` with plain numbers loses precision when `a * b` passes 2^53. Use BigInt for the product.
- You cannot mix BigInt and number: `1n + 1` throws a TypeError. Convert explicitly.
- `Math.max(...arr)` fails for very large arrays because spread uses the call stack. Use a loop.

## Recall
Why does `(a * b) % 1000000007` need BigInt when a and b are both near 1e9?

<details><summary>Answer</summary>

The product is about 10^18, which is larger than 2^53 (about 9 x 10^15). A double cannot store every integer above that, so the result is wrong. Do the product in BigInt, or split the multiplication, so each step stays exact.
</details>
