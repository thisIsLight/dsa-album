# 13 Set (abstract)
Status: `new`
Java tool: see [06 HashSet](../1-java-toolkit/06-hashset.md), [08 TreeSet](../1-java-toolkit/08-treeset.md)

## Objectives
- **Objective 1: enforce uniqueness** and test membership.
- **Objective 2: keep unique values in order** and query nearest values.
- **Objective 3: find consecutive or near-equal values** quickly.

```
Set
├── Obj 1: unique + membership   → hash set, O(1) average
├── Obj 2: ordered + nearest     → tree set, floor / ceiling
└── Obj 3: near-equal            → ordered set within a value bound
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Contains Duplicate (217) | 1 |
| 2 | Longest Consecutive Sequence (128) | 1 |
| 3 | Contains Duplicate III (220) | 3 |

## Triggers
- Unique elements, membership → set
- Sorted unique elements, nearest-value queries → ordered set

## Visual
```
Hash set:   membership O(1), no order         {5, 1, 9}  → hash buckets
Ordered set: sorted, O(log n) ops, range ops  {1, 5, 9}  → balanced tree
```

## Representation
- Hash-based: backed by a hash table (keys only).
- Tree-based: backed by a balanced BST (sorted).

## Operations
| Operation | Hash set | Tree set |
|---|---|---|
| add, contains, remove | O(1) avg | O(log n) |
| floor/ceiling (nearest) | not supported | O(log n) |
| ordered iteration | no | yes |

## Pitfalls
- Choose by need: membership only → hash; order or nearest query → tree.

## Recall
<details><summary>Answer</summary>

Which set answers "largest element ≤ x" efficiently? An ordered (tree) set.
</details>
