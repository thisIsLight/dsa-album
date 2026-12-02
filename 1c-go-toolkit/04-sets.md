# 04 Sets
Status: `new`

## Objectives
- **Objective 1: test membership** in O(1).
- **Objective 2: remove duplicates** from a list.
- **Objective 3: track visited states** in search, such as cells or pairs.

```
Sets
├── Obj 1: membership → _, ok := set[x]
├── Obj 2: dedupe     → insert each value, keep the first time it appears
└── Obj 3: visited    → set[Point{r, c}] = struct{}{}
```

Go has no set type. Use `map[T]struct{}`: the empty struct takes no memory.

| # | Canonical use | Objective |
|---|---|---|
| 1 | Contains Duplicate (217) | 2 |
| 2 | Longest Consecutive Sequence (128) | 1 |
| 3 | Number of Islands (200), visited cells | 3 |

## Triggers
- "Have I seen this?" → `map[T]struct{}`
- Visited cells on a grid → `map[Point]struct{}` or a `[][]bool`
- Need counts, not just membership → `map[T]int`

## Visual
```
set := map[int]struct{}{}
set[3] = struct{}{}
_, ok := set[1]     → ok is false
len(set)            → number of distinct values
```

## Code template
```go
seen := make(map[int]struct{})
for _, x := range nums {
    if _, ok := seen[x]; ok {
        return true
    }
    seen[x] = struct{}{}
}

// Visited cells on a grid
type Point struct{ R, C int }
visited := make(map[Point]struct{})
visited[Point{r, c}] = struct{}{}
if _, ok := visited[Point{r, c}]; !ok { /* not visited */ }

// Visited grid as a bool table (faster when the grid size is known)
vis := make([][]bool, rows)
for i := range vis {
    vis[i] = make([]bool, cols)
}
```

## Complexity
| Operation | Time |
|---|---|
| insert, lookup, delete | O(1) average |
| build from n values | O(n) |

## Pitfalls
- `map[T]bool` also works, but `struct{}` says "membership only" and saves a little space.
- Write `struct{}{}` with both braces. `struct{}` alone is a type, not a value.
- Like all maps, a nil set panics on write. Always `make` it.
- Membership needs the two-value form `_, ok := set[x]`. Checking the value alone conflates "missing" with "zero".

## Recall
Why use `map[T]struct{}` for a set in Go?

<details><summary>Answer</summary>

Go has no built-in set. A map with an empty struct value gives O(1) membership and stores no per-entry data, so it is the usual idiom. Test with `_, ok := set[x]` and insert with `set[x] = struct{}{}`.
</details>
