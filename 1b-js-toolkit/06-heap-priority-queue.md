# 06 Heap and priority queue
Status: `new`

## Objectives
- **Objective 1: get the smallest or largest item** quickly and repeatedly.
- **Objective 2: keep the best k items** while scanning a stream.
- **Objective 3: merge sorted sources** with a heap of current heads.

JavaScript has no built-in priority queue. Write the small heap class below once, then reuse it. Pass a comparator for min or max, or for pairs.

```
Heap
├── Obj 1: best item    → peek() is the root, pop() removes it
├── Obj 2: top k        → keep a heap of size k, pop when it grows
└── Obj 3: merge        → push [value, source, index] for each list head
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Kth Largest Element in a Stream (703), size k | 2 |
| 2 | Merge k Sorted Lists (23), heap of heads | 3 |
| 3 | Task Scheduler (621), max count | 1 |

## Triggers
- Need the minimum or maximum again and again → heap
- Need the k largest or smallest → heap of size k
- Merge several sorted sources → heap of current heads

## Visual
```
array form of a min-heap:
        1
      /   \
     3     2
    / \
   7   5
a = [1, 3, 2, 7, 5]     children of i are 2i+1 and 2i+2
```

## Code template
```js
class Heap {
  constructor(cmp = (a, b) => a - b) { this.a = []; this.cmp = cmp; }
  get size() { return this.a.length; }
  peek() { return this.a[0]; }
  push(x) {
    const a = this.a;
    a.push(x);
    let i = a.length - 1;
    while (i > 0) {
      const p = (i - 1) >> 1;
      if (this.cmp(a[i], a[p]) >= 0) break;
      [a[i], a[p]] = [a[p], a[i]];
      i = p;
    }
  }
  pop() {
    const a = this.a;
    const top = a[0];
    const last = a.pop();
    if (a.length > 0) {
      a[0] = last;
      let i = 0;
      for (;;) {
        const l = 2 * i + 1, r = l + 1;
        let m = i;
        if (l < a.length && this.cmp(a[l], a[m]) < 0) m = l;
        if (r < a.length && this.cmp(a[r], a[m]) < 0) m = r;
        if (m === i) break;
        [a[i], a[m]] = [a[m], a[i]];
        i = m;
      }
    }
    return top;
  }
}

const minHeap = new Heap();                     // numbers, smallest first
const maxHeap = new Heap((a, b) => b - a);      // largest first
const byDist = new Heap((p, q) => p[0] - q[0]); // pairs [dist, node]
```

## Complexity
| Operation | Time |
|---|---|
| `push` | O(log n) |
| `pop` | O(log n) |
| `peek` | O(1) |
| top k of n items with heap size k | O(n log k) |

## Pitfalls
- The comparator must return a negative number when `a` should come first. For max-heap, flip the subtraction.
- `(a, b) => a - b` is safe for numbers under 2^53 but not for huge values; use `a < b ? -1 : a > b ? 1 : 0`.
- Popping from an empty heap returns `undefined`. Check `size` first.
- Heaps do not give sorted order when you iterate `a`. Pop repeatedly to get sorted output.

## Recall
How do you turn a min-heap class into a max-heap?

<details><summary>Answer</summary>

Flip the comparator: `new Heap((a, b) => b - a)`. The heap always keeps the item that compares smallest at the top, so reversing the comparison puts the largest value at the top.
</details>
