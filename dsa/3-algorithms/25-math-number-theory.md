# 25 Math and Number Theory
Status: `new`

## Objectives
- **Objective 1: enumerate primes** up to a limit (sieve).
- **Objective 2: divisibility and common factors** (gcd, lcm, reduction).
- **Objective 3: large answers modulo a prime** (modular add, multiply, subtract).
- **Objective 4: fast power** and exponent reasoning.
- **Objective 5: count factors in a product** (trailing zeros via factors of 5).

```
Math and number theory
├── Obj 1: primes            → sieve up to n
├── Obj 2: gcd / lcm         → Euclid, lcm = a / gcd × b
├── Obj 3: modular answers   → reduce at each step, add MOD before % for subtraction
├── Obj 4: power             → square and multiply, O(log exp)
└── Obj 5: factor counting   → Σ n / 5^k
```

| # | Problem | Objective |
|---|---|---|
| 1 | Count Primes (204) | 1 |
| 2 | Greatest Common Divisor of Strings (1071) | 2 |
| 3 | Pow(x, n) (50) | 4 |
| 4 | Factorial Trailing Zeroes (172) | 5 |

## Triggers
- Count primes up to n → sieve of Eratosthenes
- Modular answer (10⁹+7) → modular arithmetic
- GCD/LCM, divisibility → Euclid
- Large power mod m → fast exponentiation

## Visual
```
Sieve up to 30:
  2 3 ~ 5 ~ 7 ~ ~ ~ 11 ~ 13 ~ ~ ~ 17 ~ 19 ~ ~ ~ 23 ~ ~ ~ 29 ~
  (cross out multiples of each prime p starting at p*p)

GCD(48, 18): 48 mod 18 = 12 → 18 mod 12 = 6 → 12 mod 6 = 0 → GCD = 6
```

## Java template
```java
// Sieve
boolean[] composite = new boolean[n + 1];
for (int i = 2; (long) i * i <= n; i++)
    if (!composite[i])
        for (int j = i * i; j <= n; j += i) composite[j] = true;

// GCD and LCM
static long gcd(long a, long b) { return b == 0 ? a : gcd(b, a % b); }
static long lcm(long a, long b) { return a / gcd(a, b) * b; }

// Modular arithmetic
static final long MOD = 1_000_000_007L;
long m = ((a % MOD) * (b % MOD)) % MOD;
long s = ((a - b) % MOD + MOD) % MOD;     // non-negative subtraction

// Fast exponentiation: base^exp mod MOD
static long pow(long base, long exp) {
    long r = 1; base %= MOD;
    while (exp > 0) {
        if ((exp & 1) == 1) r = r * base % MOD;
        base = base * base % MOD;
        exp >>= 1;
    }
    return r;
}
```

## Complexity
Sieve O(n log log n). GCD O(log min(a, b)). Fast power O(log exp).

## Pitfalls
- `(a * b) % MOD` overflows if a and b are both near MOD in int; cast to long first.
- `%` gives negative results for negative numbers; add MOD then mod again.
- `lcm` computed as `a * b / gcd` overflows; divide first.

## Recall
<details><summary>Answer</summary>

Why does the sieve start crossing out at i*i rather than 2*i? Smaller multiples of i were already crossed out by smaller primes.
</details>
