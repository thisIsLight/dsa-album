# 41 Math and Number Theory
Status: `new`
Tags: number theory
Group: Bits and math
Book ref: ch. 21.1–21.2, 22.1 (factorial and divisibility), 25 (for number theory in games)

## Objectives
- **Objective 1: enumerate primes** up to a limit with a sieve.
- **Objective 2: divisibility and common factors** with gcd and lcm.
- **Objective 3: large answers modulo a prime**: multiply, add, and subtract safely.
- **Objective 4: fast power** with square-and-multiply.
- **Objective 5: count factors in a product**, such as trailing zeros.

| # | Problem | Objective |
|---|---|---|
| 1 | Count Primes (204) | 1 |
| 2 | Greatest Common Divisor of Strings (1071) | 2 |
| 3 | Pow(x, n) (50) | 4 |
| 4 | Factorial Trailing Zeroes (172) | 5 |

## Idea
Many counting and checking problems reduce to a few facts: a prime has no divisors except 1 and itself, gcd can be found by repeated remainders, and powers can be built by squaring. Large answers are kept small by reducing modulo a prime after every step.

## Real-life usage
- Cryptography: RSA and Diffie-Hellman rely on modular exponentiation and primes.
- Hashing and random numbers: table sizes chosen as primes, and modular arithmetic in hash functions.
- Scheduling with repeating cycles: lcm of periods tells when all cycles align.
- Checksums and error codes: arithmetic modulo a fixed value.

## Why it works
Sieve: every composite number has a prime factor at most its square root, so crossing out multiples of each prime up to √n finds all composites. Euclid: `gcd(a, b) = gcd(b, a mod b)` because any common divisor of a and b also divides the remainder. Fast power: `x^n` is `(x^(n/2))²`, or one extra `x` for odd n, so each step halves the exponent.

## Limits
- Modular arithmetic on `int` overflows; cast to `long` before multiplying.
- Division modulo a prime needs a modular inverse (Fermat's theorem, only for prime moduli).
- The sieve needs O(n) memory. For n near 10⁹, use a segmented sieve.

## Complexity
| Item | Cost |
|---|---|
| Sieve up to n | O(n log log n) |
| gcd | O(log min(a, b)) |
| Fast power | O(log exponent) |

## Implementation
```java
static final long MOD = 1_000_000_007L;

// Sieve: composite[k] true when k is not prime
static boolean[] sieve(int n) {
    boolean[] composite = new boolean[n + 1];
    for (int i = 2; (long) i * i <= n; i++)
        if (!composite[i])
            for (int j = i * i; j <= n; j += i) composite[j] = true;
    return composite;
}

static long gcd(long a, long b) { return b == 0 ? a : gcd(b, a % b); }
static long lcm(long a, long b) { return a / gcd(a, b) * b; }   // divide first to limit overflow

// Modular arithmetic: keep every value reduced
static long mul(long a, long b) { return (a % MOD) * (b % MOD) % MOD; }
static long sub(long a, long b) { return ((a - b) % MOD + MOD) % MOD; }

// base^exp mod MOD by squaring
static long pow(long base, long exp) {
    long r = 1;
    base %= MOD;
    while (exp > 0) {
        if ((exp & 1) == 1) r = r * base % MOD;
        base = base * base % MOD;
        exp >>= 1;
    }
    return r;
}

// Trailing zeros of n! = number of factors of 5
static int trailingZeros(int n) {
    int count = 0;
    for (long p = 5; p <= n; p *= 5) count += n / p;
    return count;
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Segmented sieve | sieve blocks of a large range | primes in a huge interval |
| Modular inverse | `pow(a, MOD − 2)` for prime MOD | dividing modulo a prime |
| Extended Euclid | solve `ax + by = gcd(a, b)` | Diophantine equations, inverses for any modulus |
| Divisor count | from prime factorisation, product of (exponent + 1) | number of divisors |

## Pitfalls
- `(a * b) % MOD` overflows `int`. Cast to `long` first.
- `%` is negative for negative operands. Add MOD and reduce again.
- `a * b / gcd` overflows; divide before multiplying.
- Sieve: start crossing out at `i * i`, not `2 * i`; smaller multiples are already handled.

## Recall
<details><summary>Answer</summary>

Why does the sieve start crossing out at `i * i` rather than `2 * i`? Every smaller multiple of i has a smaller prime factor, so it was already crossed out earlier.
</details>
