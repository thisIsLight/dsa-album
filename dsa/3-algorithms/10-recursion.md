# 10 Recursion
Status: `new`

## Objectives
- **Objective 1: compute a value from a structure**: combine results of smaller parts (tree height, size, sum).
- **Objective 2: power by halving**: reduce a large input by half each call (fast exponentiation, divide and conquer).
- **Objective 3: memoized recursion** for overlapping subproblems (top-down DP).

```
Recursion
├── Obj 1: combine children       → f(node) = combine(f(left), f(right), node)
├── Obj 2: divide by half         → f(n) = f(n/2) × f(n/2), with an odd-case extra factor
└── Obj 3: memoize                → cache f(state) in a map; each state computed once
```

| # | Problem | Objective |
|---|---|---|
| 1 | Maximum Depth of Binary Tree (104) | 1 |
| 2 | Pow(x, n) (50) | 2 |
| 3 | Fibonacci Number (509), memoized | 3 |

## Triggers
- Problem has the same shape at smaller size → recursion
- Tree or nested structure → recursion
- Divide and conquer, or top-down DP → recursion with memoization

## Visual
```
factorial(4)
 └ 4 * factorial(3)
    └ 3 * factorial(2)
       └ 2 * factorial(1)
          └ base case: 1

Call stack depth = 4. Each frame stores its arguments and locals.
```

## Java template
```java
// Base case, then recurse on smaller input
long fact(int n) {
    if (n <= 1) return 1;
    return n * fact(n - 1);
}

// Memoized (top-down DP)
Map<Integer, Long> memo = new HashMap<>();
long fib(int n) {
    if (n <= 1) return n;
    if (memo.containsKey(n)) return memo.get(n);
    long v = fib(n - 1) + fib(n - 2);
    memo.put(n, v);
    return v;
}
```

## Complexity
Time: (number of calls) × (work per call). Space: O(recursion depth) on the stack, plus memo size.

## Pitfalls
- Missing or wrong base case → StackOverflowError.
- Java default stack handles about 10⁴ frames; deeper needs iteration or a thread with a larger stack.
- Naive fib is O(2ⁿ); memoization makes it O(n).

## Recall
<details><summary>Answer</summary>

What are the two required parts of every recursive function? A base case that stops recursion, and a recursive step on a strictly smaller input.
</details>
