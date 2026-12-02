# 16 Segment Tree and Fenwick Tree (BIT)
Status: `new`

## Objectives
- **Objective 1: range query with point updates** (sum, or min and max with a segment tree).
- **Objective 2: prefix counts over values** that change over time.
- **Objective 3: 2D range sums with updates**.

```
Segment tree / Fenwick
├── Obj 1: range + update    → O(log n) per query and per update
├── Obj 2: counts by value   → index by value rank, prefix query
└── Obj 3: 2D                → nested tree or 2D Fenwick
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Range Sum Query, Mutable (307) | 1 |
| 2 | Count of Smaller Numbers After Self (315) | 2 |
| 3 | Range Sum Query 2D, Mutable (308) | 3 |

## Triggers
- Range sum/min/max with point updates → segment tree or Fenwick
- Count of values in a range with updates → Fenwick or segment tree
- Only prefix sums (no updates) → prefix sum array instead (see Algorithms and patterns: prefix sums)

## Visual
```
Fenwick (BIT) on values [3, 2, -1, 6, 5]
index (1-based): 1  2  3  4  5
tree[i] covers range (i - lowbit(i), i]:
  tree[1] = a1           = 3
  tree[2] = a1+a2        = 5
  tree[3] = a3           = -1
  tree[4] = a1..a4       = 10
  tree[5] = a5           = 5

Segment tree (range sum):
            [0..4] = 15
          /             \
   [0..2] = 4        [3..4] = 11
   /     \            /    \
[0..1]=5 [2]=-1    [3]=6   [4]=5
```

## Java template
```java
// Fenwick: prefix sums with point update
class Fenwick {
    long[] t;
    Fenwick(int n) { t = new long[n + 1]; }
    void update(int i, long d) {               // i is 1-based
        for (; i < t.length; i += i & -i) t[i] += d;
    }
    long prefix(int i) {                       // sum of a[1..i]
        long s = 0;
        for (; i > 0; i -= i & -i) s += t[i];
        return s;
    }
}
```

## Operations
| Structure | Point update | Range query | Space |
|---|---|---|---|
| Fenwick (sum) | O(log n) | O(log n) | O(n) |
| Segment tree | O(log n) | O(log n) | O(n) (about 2n–4n) |

## Pitfalls
- Fenwick is 1-based in the standard form; index 0 breaks `i & -i`.
- Fenwick supports invertible operations (sum, XOR) easily; min/max needs a segment tree.
- Use `long` for sums that can exceed int range.

## Recall
<details><summary>Answer</summary>

Why does a Fenwick tree use `i += i & -i` for updates? Each step jumps to the next node whose range includes index i, by adding the lowest set bit.
</details>
