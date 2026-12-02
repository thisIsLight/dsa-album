# 00 Go foundations
Status: `new`

## Objectives
- **Objective 1: choose the right type**: `int` for most work, `rune` for characters, `byte` for raw bytes.
- **Objective 2: know zero values** and use `:=` for short declarations.
- **Objective 3: build small types**: structs as keys and nodes, methods for behaviour.

```
Go foundations
├── Obj 1: types        → int (64-bit on 64-bit systems), rune, byte
├── Obj 2: zero values  → 0, "", false, nil; := declares and assigns
└── Obj 3: small types  → struct with comparable fields, methods on it
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Two Sum (1), values in a map | 1 |
| 2 | Valid Anagram (242), rune counting | 1 |
| 3 | LRU Cache (146), node struct | 3 |

## Triggers
- Need an integer → `int` (use `int64` only when the problem says so)
- Need a character → `rune` (for Unicode) or `byte` (for ASCII strings)
- Need a pair or node → `struct`

## Visual
```
Value types                   Reference-like types
int, int64    integers        slice   []int     (header: pointer, len, cap)
float64       decimals        map     map[K]V   (nil map cannot be written)
rune          int32, one char pointer *T        (nil by default)
byte          uint8           struct  your type (copied on assignment)
bool, string  immutable
```

## Code template
```go
x := 5                       // declare and assign; type inferred as int
var total int                // zero value 0
var name string              // zero value ""

// Struct as a node and a comparable map key
type Point struct{ R, C int }
seen := map[Point]bool{}
seen[Point{1, 2}] = true

// Method on a type
func (p Point) Neighbours() []Point {
    return []Point{{p.R + 1, p.C}, {p.R - 1, p.C}, {p.R, p.C + 1}, {p.R, p.C - 1}}
}

// Explicit conversion; Go never converts silently
f := float64(x) / 2
```

## Complexity
Creating values is O(1). Creating a slice or map is O(size) when you fill it.

## Pitfalls
- `:=` only declares new variables. Re-using a name in the same scope with `:=` is a compile error unless at least one variable on the left is new.
- Go does not convert types implicitly: `int` plus `int64` does not compile. Convert with `int64(x)`.
- Unused local variables and unused imports are compile errors. Remove them while you practise.
- `int` is 64-bit on most judges, but its size depends on the platform. Do not assume 32-bit.

## Recall
Why can a `Point` struct be a map key, but a slice cannot?

<details><summary>Answer</summary>

Map keys must be comparable with `==`. A struct whose fields are all comparable is comparable, so `Point{1, 2}` works as a key. A slice has no `==` (it can only be compared to `nil`), so it cannot be a key. Use a struct or an array such as `[2]int` instead.
</details>
