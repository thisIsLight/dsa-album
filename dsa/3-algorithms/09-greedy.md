# 09 Greedy
Status: `new`

## Objectives
- **Objective 1: maximize non-overlapping picks** by sorting on the finish time.
- **Objective 2: reach a target or cover a range** by tracking the farthest reach so far.
- **Objective 3: balance a total with local choices**: fuel, tasks, or budget, with a proof that the local rule is safe.
- **Objective 4: minimize removals or count minimum resources** in a sorted sweep.

```
Greedy
├── Obj 1: max non-overlapping    → sort by end, take if start ≥ last end
├── Obj 2: reach / cover          → farthest = max(farthest, i + nums[i]), jump at the frontier
├── Obj 3: local choice balances  → restart the start point when the balance goes negative
└── Obj 4: min removals           → count the conflicts you must drop
```

| # | Problem | Objective |
|---|---|---|
| 1 | Non-overlapping Intervals (435) | 1 |
| 2 | Jump Game (55) | 2 |
| 3 | Jump Game II (45) | 2 |
| 4 | Gas Station (134) | 3 |
| 5 | Partition Labels (763) | 1 |

## Triggers
- Locally best choice is globally best (proof needed) → greedy
- Interval scheduling, activity selection, jump game, min coins with canonical coins → greedy
- Choice can't be undone and sorting makes the decision obvious → greedy

## Visual
```
Interval scheduling (max non-overlapping):
sort by END time, take each interval whose start ≥ last end

intervals sorted by end:  [1,3] [2,5] [4,6] [6,8]
take [1,3]  → last=3
skip [2,5]  (start 2 < 3)
take [4,6]  → last=6
take [6,8]  (start 6 ≥ 6) → total 3
```

## Java template
```java
// Max non-overlapping intervals
Arrays.sort(iv, Comparator.comparingInt(x -> x[1]));
int count = 0, lastEnd = Integer.MIN_VALUE;
for (int[] x : iv) {
    if (x[0] >= lastEnd) { count++; lastEnd = x[1]; }
}
return count;
```

## Complexity
Usually O(n log n) dominated by sort; O(n) if the input is already in the right order.

## Pitfalls
- Greedy is wrong for many problems (e.g., 0/1 knapsack). Prove the greedy choice or test it against a DP on small inputs.
- Sort key matters: sort by end for scheduling, by start for merging.
- Use `Integer.MIN_VALUE` carefully when adding to it (overflow).

## Recall
<details><summary>Answer</summary>

For maximum non-overlapping intervals, why sort by end time and not by start time? Choosing the earliest finishing interval leaves the most room; sorting by start can pick a long interval that blocks many short ones.
</details>
