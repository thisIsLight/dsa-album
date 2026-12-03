# 06 HashSet
Status: `new`

## Objectives
- **Objective 1: membership test** in O(1).
- **Objective 2: detect duplicates in one pass** with `add`'s return value.
- **Objective 3: track visited states** in graphs and search.

```
HashSet
├── Obj 1: membership   → contains(x)
├── Obj 2: duplicates   → if (!seen.add(x)) duplicate
└── Obj 3: visited      → set of states, check before expanding
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Contains Duplicate (217) | 2 |
| 2 | Longest Consecutive Sequence (128) | 1 |
| 3 | Happy Number (202) | 3 |

## Triggers
- Unique elements, membership test → `HashSet`
- "Seen before?" check with no value → `HashSet`
- Need sorted unique elements → TreeSet (page 08)

## Visual
```
HashSet<Integer> set = {5, 1, 9}
Internally: a HashMap whose keys are the elements, values are a dummy object.

add(5)       → inserted, returns true
add(5)       → already present, returns false
contains(9)  → true, O(1) average
```

## Java template
```java
Set<Integer> set = new HashSet<>();
set.add(x);                  // false if already present
set.contains(x);
set.remove(x);
set.size();

// Seen-before check
if (!seen.add(x)) { /* duplicate */ }

// Set from an array or list
Set<Integer> s = new HashSet<>(Arrays.asList(1, 2, 3));
```

## Complexity
| Operation | Average | Worst |
|---|---|---|
| `add`, `contains`, `remove` | O(1) | O(log n) (treeified) |
| iteration | O(capacity + n) | |

## Pitfalls
- Same `equals`/`hashCode` contract as HashMap keys.
- Iteration order is not sorted or insertion-ordered.
- `set.add(x)` returns a boolean. Use it to detect duplicates in one step.
- For a range query ("smallest element ≥ x"), a HashSet cannot help. Use TreeSet.

## Recall
<details><summary>Answer</summary>

How do you detect a duplicate in one line? `if (!seen.add(x))`. `add` returns false when the element is already present.
</details>
