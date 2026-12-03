# 23 Intervals
Status: `new`

## Objectives
- **Objective 1: merge overlapping intervals** into a minimal set.
- **Objective 2: insert or update** an interval in a sorted list.
- **Objective 3: maximum non-overlapping subset or minimum removals** (greedy by end, see page 09).
- **Objective 4: maximum simultaneous overlap** (sweep of sorted starts and ends).

```
Intervals
├── Obj 1: merge                 → sort by start, extend the last output interval
├── Obj 2: insert                → copy before, merge overlapping, copy after
├── Obj 3: max non-overlapping   → sort by end, greedy → page 09
└── Obj 4: max overlap           → sweep: +1 at start, −1 at end, track max
```

| # | Problem | Objective |
|---|---|---|
| 1 | Merge Intervals (56) | 1 |
| 2 | Insert Interval (57) | 2 |
| 3 | Non-overlapping Intervals (435) | 3 |
| 4 | Car Pooling (1094) | 4 |

## Triggers
- Merge overlapping intervals → sort by start, sweep
- Count rooms, max concurrent meetings → sweep line or heap
- Insert or remove intervals in a sorted list → sorted sweep

## Visual
```
Merge: [1,3] [2,6] [8,10] [15,18]
sort by start, extend while overlapping:
[1,3] + [2,6] → [1,6]   (2 ≤ 3)
[1,6] + [8,10] → no overlap, emit [1,6]
result: [1,6] [8,10] [15,18]
```

## Java template
```java
// Merge intervals
Arrays.sort(iv, Comparator.comparingInt(a -> a[0]));
List<int[]> out = new ArrayList<>();
for (int[] cur : iv) {
    if (out.isEmpty() || out.get(out.size() - 1)[1] < cur[0]) {
        out.add(cur.clone());
    } else {
        out.get(out.size() - 1)[1] = Math.max(out.get(out.size() - 1)[1], cur[1]);
    }
}
return out.toArray(new int[0][]);

// Max concurrent intervals (sweep with sorted events)
int[] starts = Arrays.stream(iv).mapToInt(a -> a[0]).sorted().toArray();
int[] ends = Arrays.stream(iv).mapToInt(a -> a[1]).sorted().toArray();
int i = 0, j = 0, cur = 0, best = 0;
while (i < starts.length) {
    if (starts[i] < ends[j]) { cur++; best = Math.max(best, cur); i++; }
    else { cur--; j++; }
}
return best;
```

## Complexity
Sort dominates: O(n log n). Sweep: O(n).

## Pitfalls
- Touching intervals: decide whether `[1,2]` and `[2,3]` overlap (`<` vs `<=`).
- `cur.clone()` avoids mutating the input.
- Sort by start, not end, for merging; by end for scheduling (see greedy).

## Recall
<details><summary>Answer</summary>

Why sort starts and ends separately in the max-concurrent sweep? Each start adds one, each end removes one; the two sorted arrays let you process events in time order.
</details>
