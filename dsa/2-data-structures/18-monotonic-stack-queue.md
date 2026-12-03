# 18 Monotonic Stack and Monotonic Queue
Status: `new`
Java tool: [Stack/Deque](../1-java-toolkit/12-stack.md), [Deque](../1-java-toolkit/10-deque.md)

## Objectives
- **Objective 1: find the next greater or smaller element** for every position.
- **Objective 2: track the extreme of a sliding window** in O(1) per step.
- **Objective 3: find the largest region bounded by shorter neighbours** (histograms).

```
Monotonic structure
├── Obj 1: next greater / smaller   → monotonic stack, pop when the new value wins
├── Obj 2: window extreme           → monotonic deque, drop from the front when stale
└── Obj 3: bounded region           → stack of increasing heights, width from indices
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Next Greater Element I (496) | 1 |
| 2 | Sliding Window Maximum (239) | 2 |
| 3 | Largest Rectangle in Histogram (84) | 3 |

## Triggers
- Next greater / smaller element → monotonic stack
- Max or min of every sliding window → monotonic deque
- Histogram area, stock span → monotonic stack

## Visual
```
Monotonic decreasing stack (next greater element):
input (index: value): 0:2  1:1  2:5  3:3  4:6
stack holds values, bottom → top (decreasing):

i=0 push 2            stack [2]
i=1 push 1            stack [2, 1]
i=2 value 5 arrives:  pop 1 (next = 5), pop 2 (next = 5), push 5 → [5]
i=3 push 3            stack [5, 3]
i=4 value 6 arrives:  pop 3 (next = 6), pop 5 (next = 6), push 6 → [6]
end: 6 has no next greater → -1
```

## Java template
```java
// Next greater element index for each i
int[] next = new int[n];
Arrays.fill(next, -1);
Deque<Integer> st = new ArrayDeque<>();      // indices
for (int i = 0; i < n; i++) {
    while (!st.isEmpty() && nums[st.peek()] < nums[i]) {
        next[st.pop()] = nums[i];
    }
    st.push(i);
}
```

## Operations
| Operation | Time |
|---|---|
| each element pushed/popped at most once | O(n) total |
| space | O(n) |

## Pitfalls
- Store indices when you need distance or window bounds.
- Decide strictness (`<` vs `<=`) for duplicates; it changes the answer.
- Sliding window max uses a deque: drop the front when its index leaves the window.

## Recall
<details><summary>Answer</summary>

Why is a monotonic stack O(n) overall even though it has a while loop inside a for loop? Each index is pushed once and popped at most once, so the total work is bounded by 2n.
</details>
