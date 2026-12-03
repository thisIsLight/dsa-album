# 20 Knapsack
Status: `new`

## Objectives
- **Objective 1: maximize value under capacity** (0/1, each item once).
- **Objective 2: subset-sum feasibility**: is there a subset that hits a target exactly?
- **Objective 3: count ways with unlimited reuse** (unbounded combinations).
- **Objective 4: count signed or two-dimensional choices**: signs for a target, or two budgets at once.

```
Knapsack family
├── Obj 1: max value, 0/1         → dp[w] = max(dp[w], dp[w − wt] + val), w downward
├── Obj 2: subset-sum feasible    → dp[s] = dp[s] OR dp[s − x], boolean
├── Obj 3: unbounded count        → dp[s] += dp[s − coin], w upward
└── Obj 4: two budgets            → dp[m][n], 2D knapsack
```

| # | Problem | Objective |
|---|---|---|
| 1 | Partition Equal Subset Sum (416) | 2 |
| 2 | Target Sum (494) | 4 |
| 3 | Coin Change II (518) | 3 |
| 4 | Ones and Zeroes (474) | 4 |
| 5 | Last Stone Weight II (1049) | 2 |

## Triggers
- Choose items with weight limit, maximize value → 0/1 knapsack
- Each item usable unlimited times → unbounded knapsack
- Partition into two equal sums, subset sum → 0/1 knapsack (boolean)

## Visual
```
items (weight, value): (1,1) (3,4) (4,5) (5,7), capacity 7

dp[w] = best value with capacity w (0/1: iterate w downward)

w:   0 1 2 3 4 5 6 7
dp:  0 1 1 4 5 7 8 9   → dp[7] = 9 (take items (3,4) + (4,5))
```
Note: iterate capacity from high to low so each item is used at most once.

## Java template
```java
// 0/1 knapsack, 1D
int[] dp = new int[cap + 1];
for (int i = 0; i < n; i++) {
    for (int w = cap; w >= wt[i]; w--) {          // downward: 0/1
        dp[w] = Math.max(dp[w], dp[w - wt[i]] + val[i]);
    }
}
return dp[cap];

// Unbounded: iterate upward
for (int w = wt[i]; w <= cap; w++) dp[w] = Math.max(dp[w], dp[w - wt[i]] + val[i]);
```

## Complexity
Time O(n·cap), space O(cap).

## Pitfalls
- Upward loop for 0/1 reuses an item; downward loop for unbounded misses reuse.
- Subset sum: use boolean `dp[w]` instead of max value.
- Pseudo-polynomial: O(n·cap) is not polynomial in input bits when cap is huge.

## Recall
<details><summary>Answer</summary>

Which direction does the capacity loop run for a 0/1 knapsack, and why? Downward, so each item's update reads the previous item's row and it is not counted twice.
</details>
