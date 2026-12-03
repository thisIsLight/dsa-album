# 04 ArrayList
Status: `new`

## Objectives
- **Objective 1: hold a growing sequence** with index access.
- **Objective 2: build lists of lists**: adjacency lists, rows of a triangle.
- **Objective 3: sort and search with a comparator** on objects.

```
ArrayList
├── Obj 1: sequence         → add, get(i), set(i)
├── Obj 2: nested lists     → List<List<Integer>>, new ArrayList<>() per row
└── Obj 3: sort             → list.sort(comparator)
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Pascal's Triangle (118) | 2 |
| 2 | Course Schedule (207), adjacency list | 2 |
| 3 | Insert Interval (57) | 1 |

## Triggers
- Dynamic size, index access, append-heavy → `ArrayList`
- Need a list of arrays or pairs → `List<int[]>` or `List<List<Integer>>`
- Need sorted removal or front insertion → not `ArrayList` (use Deque or TreeSet)

## Visual
```
List<Integer> list = new ArrayList<>();

backing array (resized by ~1.5x when full):
[ 3 | 8 | 5 | _ | _ ]     size = 3, capacity = 5
  0   1   2   3   4

add(x)       → writes at size, O(1) amortized
add(i, x)    → shifts right from i, O(n)
remove(i)    → shifts left,       O(n)
get(i)       → direct index,       O(1)
```

## Java template
```java
List<Integer> list = new ArrayList<>();
list.add(x);                    // append
list.add(i, x);                 // insert at index
list.get(i);
list.set(i, x);
list.remove(i);                 // int index → removes by position
list.remove(Integer.valueOf(x));// Object → removes by value
list.size();
list.contains(x);               // O(n)
Collections.sort(list);
list.sort(Comparator.reverseOrder());

// Jagged list of lists
List<List<Integer>> adj = new ArrayList<>();
for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
```

## Complexity
| Operation | Time |
|---|---|
| `get`, `set` | O(1) |
| `add` at end | O(1) amortized |
| `add`/`remove` at index | O(n) |
| `contains`, `indexOf` | O(n) |
| `size` | O(1) |

## Pitfalls
- `remove(int)` vs `remove(Object)`: `list.remove(1)` removes index 1. For a value `1`, use `list.remove(Integer.valueOf(1))`.
- `Arrays.asList(...)` is fixed size. `add` throws `UnsupportedOperationException`. Wrap in `new ArrayList<>(...)`.
- Removing inside a for-each loop throws `ConcurrentModificationException`. Use an iterator or a reverse index loop.
- `get(i)` with `i ≥ size()` throws `IndexOutOfBoundsException`.

## Recall
<details><summary>Answer</summary>

What is the difference between `list.remove(1)` and `list.remove(Integer.valueOf(1))`? The first removes by index 1. The second removes the first element whose value is 1.
</details>
