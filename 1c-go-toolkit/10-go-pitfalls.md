# 10 Go pitfalls checklist
Status: `new`

## Objectives
- **Objective 1: avoid panics** from nil maps and out-of-range indexes.
- **Objective 2: avoid aliasing bugs** from slices and loops.
- **Objective 3: keep the code compiling** on the first run.

```
Pitfalls
├── Obj 1: panics      → make maps, check len before s[len-1]
├── Obj 2: aliasing    → copy sub-slices, keep append's return value
└── Obj 3: compilation → use every variable and import, convert types
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Any counting problem (242, 1) | 1 |
| 2 | Any grid problem (200, 994) | 2 |
| 3 | Any problem with a heap (703, 23) | 3 |

## Triggers
- Writing a map → check it was made with `make`
- Writing a sub-slice → decide if you need a copy
- Writing a loop with `range` → the value is a copy of the element

## Visual
```
Before you submit, check:
[ ] make() maps and slices     [ ] s = append(s, x)
[ ] len check before s[len-1]  [ ] copy when sharing memory matters
[ ] no unused variables        [ ] explicit type conversions
[ ] heap uses pointer receiver [ ] sort.SliceStable when order matters
```

## Code template
```go
// Range value is a copy: change through the index
for i := range nums {
    nums[i] *= 2
}

// Guard before reading the top of a stack
if len(st) > 0 {
    top := st[len(st)-1]
    _ = top
}
```

## Complexity
Pitfalls do not change complexity, but a nil-map write or an index panic ends the run, and aliasing gives wrong answers that look plausible.

## Pitfalls
- Writing to a nil map panics. `var m map[int]int` is nil until you call `make`.
- `for _, v := range xs { v = 0 }` changes only the copy. Use the index to change elements.
- Declared and unused variables fail to compile, and so do unused imports. Remove them before running.
- `:=` inside an `if` or `for` creates a new variable. A value assigned there does not reach the outer one.

## Recall
Name three checks you run on a Go solution before submitting.

<details><summary>Answer</summary>

Make every map and slice with `make` before writing, keep the return value of `append`, and guard `s[len(s)-1]` with a length check. Also remove unused variables and imports, and convert types explicitly. Any three of these are a good answer.
</details>
