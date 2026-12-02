# 00 Array (structure)
Status: `new`
Java tool: see [01 Arrays](../1-java-toolkit/01-arrays.md)

## Objectives
- **Objective 1: store a fixed collection** and access any element by position.
- **Objective 2: scan a range** of contiguous data in order.
- **Objective 3: update in place**, paying for shifts when inserting or deleting in the middle.

```
Array
├── Obj 1: store and access   → a[i] in O(1)
├── Obj 2: contiguous scan    → sequential reads, cache-friendly
└── Obj 3: in-place update    → a[i] = x in O(1); middle insert/delete is O(n)
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Product of Array Except Self (238) | 2 |
| 2 | Rotate Array (189) | 3 |
| 3 | Trapping Rain Water (42) | 2 |

## Triggers
- Fixed size, index-based access, cache-friendly scans → array
- Need O(1) random access → array

## Visual
```
Memory: one contiguous block

addr:  1000  1004  1008  1012  1016
value: [ 4 ] [ 7 ] [ 1 ] [ 9 ] [ 3 ]
index:   0     1     2     3     4

a[i] address = base + i * elementSize   → O(1) access
```

## Representation
- One contiguous block; elements of the same type.
- Index is arithmetic on the base address, so access is O(1).
- Insertion/deletion in the middle shifts the tail: O(n).
- Contiguity gives CPU cache locality, which is why scans are fast in practice.

## Operations
| Operation | Time |
|---|---|
| access by index | O(1) |
| update by index | O(1) |
| search (unsorted) | O(n) |
| insert/delete at end (fixed array) | O(1) if space, else resize |
| insert/delete at index | O(n) |

## Pitfalls
- A "resizable" array is really a new array copied to double capacity (see ArrayList).
- Arrays don't know their own length changes; `length` is fixed at creation.

## Recall
<details><summary>Answer</summary>

Why is random access O(1)? The address is computed directly as base + index × element size, with no traversal.
</details>
