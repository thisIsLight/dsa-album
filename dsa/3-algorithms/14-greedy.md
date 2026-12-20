# 14 Greedy
Status: `new`
Tags: greedy, sorting
Group: Greedy and scheduling
Book ref: ch. 6.1–6.5

## Objectives
- **Objective 1: maximise non-overlapping picks** by sorting on finish time.
- **Objective 2: reach a target or cover a range** by tracking the farthest reach so far.
- **Objective 3: balance a running total with local choices**, restarting when the balance goes negative.
- **Objective 4: minimise the number of removals** by counting the conflicts you must drop.

| # | Problem | Objective |
|---|---|---|
| 1 | Non-overlapping Intervals (435) | 1 |
| 2 | Jump Game (55) | 2 |
| 3 | Jump Game II (45) | 2 |
| 4 | Gas Station (134) | 3 |
| 5 | Partition Labels (763) | 1 |

## Idea
At each step, take the choice that looks best right now, and never come back to change it. This works when a local rule can be proven to lead to a global optimum, typically by an exchange argument: any optimal solution can be changed to use the greedy choice without getting worse.

## Real-life usage
- Scheduling meetings in one room: take the meeting that ends earliest, then the next that starts after it.
- Choosing charging stops on a trip: go as far as possible before refuelling.
- Packing tasks onto machines by deadline: process the most urgent task first.
- Huffman coding for compression: merge the two least frequent symbols first (ch. 6.5 of the book).

## Why it works
For interval scheduling, the earliest-finishing interval leaves at least as much room as any other first choice. Swapping it into an optimal solution never reduces the count, so there is always an optimal answer that starts with the greedy pick. Repeating the argument gives the whole solution. A greedy rule without such a proof is a guess.

## Limits
- Greedy is wrong for many problems. Coin change with coins {1, 3, 4} and target 6 gives 4+1+1 (3 coins), but 3+3 uses 2.
- The proof is the hard part. Test the rule against a brute-force or DP on small random inputs before trusting it.
- Sorting usually dominates the cost, so the greedy step itself is cheap.

## Complexity
| Item | Cost |
|---|---|
| Time | O(n log n) for sorting, O(n) for the scan |
| Space | O(1) beyond sorting |

## Implementation
```java
// Maximum number of non-overlapping intervals (sort by end time)
static int maxNonOverlapping(int[][] iv) {
    Arrays.sort(iv, Comparator.comparingInt(x -> x[1]));
    int count = 0, lastEnd = Integer.MIN_VALUE;
    for (int[] x : iv) {
        if (x[0] >= lastEnd) { count++; lastEnd = x[1]; }
    }
    return count;
}

// Jump Game: can we reach the last index? Track the farthest reachable index.
static boolean canJump(int[] nums) {
    int farthest = 0;
    for (int i = 0; i < nums.length; i++) {
        if (i > farthest) return false;            // stuck before reaching i
        farthest = Math.max(farthest, i + nums[i]);
    }
    return true;
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Sort by start | merge overlapping intervals | merging, not selecting |
| Jump Game II | count jumps, extend the frontier level by level | minimum jumps |
| Balance restart | when the running sum goes negative, restart after this index | Gas Station, circular totals |
| Deadline scheduling | sort by deadline, use a heap to drop the worst | maximise tasks done before deadlines |

## Pitfalls
- Sort key matters: by end for choosing intervals, by start for merging.
- Accepting greedy without a proof. Check against brute force on small inputs.
- `Integer.MIN_VALUE` plus a positive number is not a problem here, but adding to it in other places can overflow.

## Recall
<details><summary>Answer</summary>

Why sort by end time for maximum non-overlapping intervals and not by start time? The earliest-finishing interval leaves the most room for later ones. Sorting by start can pick a long interval that blocks many short ones.
</details>
