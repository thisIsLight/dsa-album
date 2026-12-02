# 02 Linked List
Status: `new`
Java tool: `LinkedList` exists, but interviews use hand-written `ListNode` (see Java template)

## Objectives
- **Objective 1: insert or delete at a known node** in O(1), with no shifting.
- **Objective 2: traverse with two pointers** to find cycles or middles.
- **Objective 3: rewire pointers in place**: reversal and merging.

```
Linked list
├── Obj 1: local edit     → relink prev.next and node.next
├── Obj 2: two pointers   → slow and fast, cycle or middle
└── Obj 3: rewire         → save next, change next, advance
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Reverse Linked List (206) | 3 |
| 2 | Linked List Cycle (141) | 2 |
| 3 | Merge Two Sorted Lists (21) | 3 |
| 4 | LRU Cache (146), doubly linked part | 1 |

## Triggers
- Insert/delete at a known node pointer, no shifting → linked list
- Cycle detection, reversal, merge sorted lists → linked list problem
- Need random access by index → NOT a linked list (use an array)

## Visual
```
Singly:    head → [1|•] → [2|•] → [3|null]
Doubly:    null ← [•|1|•] ⇄ [•|2|•] ⇄ [•|3|•] → null
                    prev  val next

Insert 9 after node 1:
  [1] → [9] → [2] → [3]      only two pointers change
```

## Representation
- Each node holds a value and pointer(s) to neighbours.
- Nodes are scattered in memory: no cache locality.
- Singly: `next` only. Doubly: `prev` and `next`.

## Java template
```java
class ListNode {
    int val; ListNode next;
    ListNode(int v) { val = v; }
}

// Reverse in place
ListNode prev = null, cur = head;
while (cur != null) {
    ListNode nxt = cur.next;
    cur.next = prev;
    prev = cur;
    cur = nxt;
}
return prev;

// Fast/slow pointers: cycle or middle
ListNode slow = head, fast = head;
while (fast != null && fast.next != null) {
    slow = slow.next; fast = fast.next.next;
    if (slow == fast) break;   // cycle
}
```

## Operations
| Operation | Time |
|---|---|
| access by index | O(n) |
| insert/delete at known node | O(1) |
| search | O(n) |
| insert at head | O(1) |

## Pitfalls
- Losing the `next` pointer during reversal (save `nxt` first).
- Forgetting the dummy head when the head itself might change.
- Null checks: check `fast != null && fast.next != null` before `fast.next.next`.

## Recall
<details><summary>Answer</summary>

Why does reversal need a saved `next` pointer? Setting `cur.next = prev` overwrites the link to the rest of the list, so it must be saved first.
</details>
