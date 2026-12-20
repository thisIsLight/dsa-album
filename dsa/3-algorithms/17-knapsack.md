# 17 Knapsack
Status: `new`
Tags: DP, knapsack
Group: Dynamic programming
Book ref: ch. 7.4, 27.2 (knapsack with sum n)

## Objectives
- **Objective 1: maximise value under a capacity** (0/1, each item once).
- **Objective 2: subset-sum feasibility**: is there a subset that hits a target exactly?
- **Objective 3: count ways with unlimited reuse** (unbounded combinations).
- **Objective 4: two budgets at once**, or signed choices toward a target.

| # | Problem | Objective |
|---|---|---|
| 1 | Partition Equal Subset Sum (416) | 2 |
| 2 | Target Sum (494) | 4 |
| 3 | Coin Change II (518) | 3 |
| 4 | Ones and Zeroes (474) | 4 |
| 5 | Last Stone Weight II (1049) | 2 |

## Idea
Process items one at a time. For each capacity, decide whether to include the current item: either keep the best value without it, or take it and add its value to the best value for the remaining capacity. A 1D table works if capacities are updated from high to low, so each item is used at most once.

## Real-life usage
- Budget allocation: choose projects that fit a fixed budget for the highest total benefit.
- Cargo loading: fill a truck with the most valuable boxes under a weight limit.
- Splitting bills or groups into equal halves (subset sum).
- Cutting stock: fit required pieces into standard lengths with the least waste.

## Why it works
The table `dp[w]` stores the best value achievable with capacity `w` using the items seen so far. Adding item `i` either leaves `dp[w]` unchanged or uses the item and reads the value for capacity `w − weight`. Going downward means `dp[w − weight]` still holds the value from before this item, so no item is counted twice.

## Limits
- Pseudo-polynomial: time is O(n · capacity). With huge capacities this is slow, even though it looks polynomial.
- For very large capacities, use a different method such as meet in the middle (page 30) or branch and bound.
- Subset-sum with huge targets needs bitsets or other tricks.

## Complexity
| Item | Cost |
|---|---|
| Time | O(n · capacity) |
| Space | O(capacity) |

## Implementation
```java
// 0/1 knapsack: maximum value with total weight <= cap
static int knapsack(int[] wt, int[] val, int cap) {
    int[] dp = new int[cap + 1];
    for (int i = 0; i < wt.length; i++) {
        for (int w = cap; w >= wt[i]; w--) {          // downward: each item once
            dp[w] = Math.max(dp[w], dp[w - wt[i]] + val[i]);
        }
    }
    return dp[cap];
}

// Subset sum: can some subset of nums add up to target?
static boolean canPartition(int[] nums) {
    int total = 0;
    for (int x : nums) total += x;
    if (total % 2 != 0) return false;
    int target = total / 2;
    boolean[] can = new boolean[target + 1];
    can[0] = true;
    for (int x : nums)
        for (int s = target; s >= x; s--)
            can[s] |= can[s - x];
    return can[target];
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Unbounded | iterate capacity upward | each item usable many times |
| Count ways | `dp[s] += dp[s - x]` | Coin Change II |
| Two budgets | 2D table, `dp[m][n]` | Ones and Zeroes |
| Signed sum | count ways to reach target with + or − | Target Sum |
| Reconstruct items | keep a choice table | need which items were taken |

## Pitfalls
- Loop direction: downward for 0/1, upward for unbounded.
- Subset sum uses boolean `dp`, not maximum value.
- Pseudo-polynomial: the cost grows with the capacity value, not with its bit length.

## Recall
<details><summary>Answer</summary>

Which direction does the capacity loop run for 0/1 knapsack, and why? Downward. Each update then reads the row from before this item was processed, so the item cannot be used twice.
</details>
