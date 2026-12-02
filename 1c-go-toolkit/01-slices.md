# 01 Slices
Status: `new`

## Objectives
- **Objective 1: read and write by index** in O(1).
- **Objective 2: grow and cut slices** with `append` and `[lo:hi]`.
- **Objective 3: build 2D grids** with one slice per row.

```
Slices
├── Obj 1: index access  → s[i], s[i] = x
├── Obj 2: growth        → s = append(s, x), always keep the return value
└── Obj 3: grid          → make([][]int, r), then make each row
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Spiral Matrix (54) | 3 |
| 2 | Climbing Stairs (70), dp slice | 1 |
| 3 | Insert Interval (57), append | 2 |

## Triggers
- Size unknown up front → slice with `append`
- Size known → `make([]int, n)`
- 2D grid → `make([][]int, r)` then `make([]int, c)` per row

## Visual
```
s := []int{4, 7, 1, 9}
header: ptr → [4 7 1 9]   len 4   cap 4
sub := s[1:3]             shares the array: sub = [7 1], cap 3
```

## Code template
```go
dp := make([]int, n+1)              // n+1 zeros
buf := make([]int, 0, 16)           // length 0, room for 16 without reallocating
buf = append(buf, 5)                // keep the returned slice

// 2D grid with separate rows
grid := make([][]int, r)
for i := range grid {
    grid[i] = make([]int, c)
}

// Copy a slice
dup := make([]int, len(s))
copy(dup, s)

// Walk the four neighbours
dirs := [][2]int{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}
for _, d := range dirs {
    nr, nc := r+d[0], c+d[1]
    _, _ = nr, nc
}
```

## Complexity
| Operation | Time |
|---|---|
| `s[i]` read or write | O(1) |
| `append` | O(1) amortised |
| `s[lo:hi]` | O(1), shares memory |
| `copy` of k items | O(k) |

## Pitfalls
- `append` may return a new array. Always write `s = append(s, x)`.
- `s[lo:hi]` shares memory with `s`. Changing the sub-slice changes the original. Use `copy` when you need independence.
- `[][]int` rows are not allocated by `make` alone. Each row needs its own `make`.
- Indexing past `len` panics, even if `cap` is larger. Only `append` grows the length.

## Recall
Why must you write `s = append(s, x)` and not just `append(s, x)`?

<details><summary>Answer</summary>

`append` returns a slice that may point to a new, larger array when capacity runs out. If you drop the return value, the caller keeps the old length, so the new element is lost. Always assign the result back.
</details>
