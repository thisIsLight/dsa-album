# 19 Recursion
Status: `new`
Tags: recursion, divide and conquer, DP
Group: Recursion and search
Book ref: ch. 3.3 (divide and conquer), 7.1 (memoisation)

## Objectives
- **Objective 1: combine results from smaller parts**: tree height, subtree size, sums over nested structures.
- **Objective 2: divide by half**: fast exponentiation and divide-and-conquer.
- **Objective 3: memoised recursion** for overlapping subproblems (top-down DP).

| # | Problem | Objective |
|---|---|---|
| 1 | Maximum Depth of Binary Tree (104) | 1 |
| 2 | Pow(x, n) (50) | 2 |
| 3 | Fibonacci Number (509), memoised | 3 |

## Idea
A recursive function solves a problem by solving the same problem on a smaller input, then combining the answers. Every correct recursion has a base case that stops it and a step that moves strictly toward that base case. The call stack holds the state of each unfinished call.

## Real-life usage
- Walking nested folders: total size of a directory tree.
- Parsing nested data such as JSON or an arithmetic expression with brackets.
- Fast exponentiation in cryptography, where a power is computed in log steps.
- Computing a value over a hierarchy, such as the total headcount under a manager.

## Why it works
Induction. If the function is correct on smaller inputs and the base case is correct, it is correct on the input. For divide and conquer, the answer for a whole range is built from answers for its halves, so each level of the recursion does a bounded amount of combining work.

## Limits
- Each call uses stack space. Java's default stack handles roughly 10⁴ frames; deeper recursion overflows with `StackOverflowError`.
- Naive recursion on overlapping subproblems repeats work. Naive Fibonacci is O(2ⁿ); memoisation makes it O(n).
- The base case must be reached. A missing or wrong base case never returns.

## Complexity
| Item | Cost |
|---|---|
| Time | (number of calls) × (work per call) |
| Space | O(depth) for the stack, plus any memo table |

## Implementation
```java
// Base case, then recursion on a strictly smaller input
static long factorial(int n) {
    if (n <= 1) return 1;
    return n * factorial(n - 1);
}

// Fast power by halving: x^n in O(log n) multiplications
static double myPow(double x, long n) {
    if (n < 0) { x = 1 / x; n = -n; }
    if (n == 0) return 1;
    double half = myPow(x, n / 2);
    return (n % 2 == 0) ? half * half : half * half * x;
}

// Memoised Fibonacci (top-down DP)
static final Map<Integer, Long> memo = new HashMap<>();
static long fib(int n) {
    if (n <= 1) return n;
    if (memo.containsKey(n)) return memo.get(n);
    long v = fib(n - 1) + fib(n - 2);
    memo.put(n, v);
    return v;
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Tree combine | return a value from children, combine at the node | height, size, sums |
| Divide and conquer | split the input, solve both halves, merge | merge sort, closest pair |
| Memoisation | cache results by state | overlapping subproblems |
| Iterative rewrite | explicit stack | deep recursion risk |

## Pitfalls
- Missing or wrong base case gives `StackOverflowError`.
- Recursion on a state that is not smaller never ends.
- Memoise with a key that captures everything the result depends on.

## Recall
<details><summary>Answer</summary>

What are the two required parts of every recursive function? A base case that stops the recursion, and a recursive step on a strictly smaller input.
</details>
