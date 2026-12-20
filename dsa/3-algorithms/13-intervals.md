# 13 Intervals
Status: `new`
Tags: interval, greedy, sorting
Group: Greedy and scheduling
Book ref: ch. 6.2 (scheduling), 30 (sweep line)

## Objectives
- **Objective 1: merge overlapping intervals** into a minimal set.
- **Objective 2: insert or update** an interval in a sorted list.
- **Objective 3: maximum non-overlapping subset** (greedy by end, page 09).
- **Objective 4: maximum simultaneous overlap** with a sweep over starts and ends.

| # | Problem | Objective |
|---|---|---|
| 1 | Merge Intervals (56) | 1 |
| 2 | Insert Interval (57) | 2 |
| 3 | Non-overlapping Intervals (435) | 3 |
| 4 | Car Pooling (1094) | 4 |

## Idea
Sort intervals so that overlaps become neighbours. Then one pass decides, for each interval, whether it extends the last result or starts a new one. For maximum overlap, treat each start as +1 and each end as −1, sort the events, and track the running total.

## Real-life usage
- Calendar tools: merge busy blocks into free and busy periods.
- Meeting rooms: the fewest rooms needed is the maximum number of meetings running at once.
- Hotel or venue booking: check that a new booking fits between existing ones.
- Time-series maintenance windows: combine overlapping outage windows into one report.

## Why it works
After sorting by start, an interval can only overlap the last merged interval, because earlier ones end before it starts. So checking against the last result is enough. For overlap counting, the running total after processing events in time order equals the number of intervals active at that moment.

## Limits
- Sorting dominates the cost: O(n log n).
- Touching intervals (end of one equals start of next) need a rule: are they overlapping? Decide and state it.
- Insert into a sorted list is linear if the list is an array; use a balanced tree for many insertions.

## Complexity
| Problem | Time | Space |
|---|---|---|
| Merge | O(n log n) | O(n) |
| Max overlap | O(n log n) | O(n) |

## Implementation
```java
// Merge overlapping intervals (touching intervals merge)
static int[][] merge(int[][] iv) {
    Arrays.sort(iv, Comparator.comparingInt(a -> a[0]));
    List<int[]> out = new ArrayList<>();
    for (int[] cur : iv) {
        if (out.isEmpty() || out.get(out.size() - 1)[1] < cur[0]) {
            out.add(cur.clone());
        } else {
            int[] last = out.get(out.size() - 1);
            last[1] = Math.max(last[1], cur[1]);
        }
    }
    return out.toArray(new int[0][]);
}

// Maximum number of intervals active at the same time (rooms needed)
static int minRooms(int[][] iv) {
    int n = iv.length;
    int[] starts = new int[n], ends = new int[n];
    for (int i = 0; i < n; i++) { starts[i] = iv[i][0]; ends[i] = iv[i][1]; }
    Arrays.sort(starts);
    Arrays.sort(ends);
    int i = 0, j = 0, cur = 0, best = 0;
    while (i < n) {
        if (starts[i] < ends[j]) { cur++; best = Math.max(best, cur); i++; }
        else { cur--; j++; }           // an end at the same time as a start frees the room first
    }
    return best;
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Insert interval | copy before, merge overlapping, copy after | update a sorted list |
| Count overlaps at a point | sweep with events | how many active at time t |
| Remove to make non-overlapping | greedy by end, count the rest | minimum removals |
| Meeting rooms with heap | sort by start, heap of end times | assign specific rooms |

## Pitfalls
- Decide how touching intervals behave, and be consistent (`<` versus `<=`).
- `clone()` avoids changing the input.
- Sort by start for merging, by end for choosing non-overlapping intervals.

## Recall
<details><summary>Answer</summary>

Why sort starts and ends separately in the overlap sweep? Each start adds one room and each end frees one. Sorted arrays let the sweep process events in time order without pairing them.
</details>
