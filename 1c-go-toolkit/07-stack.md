# 07 Stack
Status: `new`

## Objectives
- **Objective 1: match pairs** such as brackets with last-in first-out order.
- **Objective 2: remember the last unresolved item** in a scan.
- **Objective 3: simulate recursion** explicitly when depth is large.

```
Stack
├── Obj 1: matching   → push openers, pop on closers
├── Obj 2: last seen  → top of stack is the nearest unresolved item
└── Obj 3: iterative  → slice of states instead of recursive calls
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Valid Parentheses (20) | 1 |
| 2 | Daily Temperatures (739), monotonic | 2 |
| 3 | Evaluate Reverse Polish Notation (150) | 1 |

## Triggers
- Matching or nesting → stack
- Nearest previous larger or smaller value → monotonic stack
- Deep recursion risk → explicit loop with a slice

## Visual
```
"([])" scan:
push '('      stack: [ ( ]
push '['      stack: [ ( [ ]
']' pops '['  stack: [ ( ]        match, keep going
')' pops '('  stack: [ ]          match, empty at the end → valid
```

## Code template
```go
pairs := map[rune]rune{')': '(', ']': '[', '}': '{'}
st := []rune{}
for _, ch := range s {
    if open, ok := pairs[ch]; ok {
        if len(st) == 0 || st[len(st)-1] != open {
            return false
        }
        st = st[:len(st)-1]         // pop
    } else {
        st = append(st, ch)         // push
    }
}
return len(st) == 0
```

## Complexity
| Operation | Time |
|---|---|
| push (`append`), pop (`[:n-1]`) | O(1) amortised |
| top `st[len(st)-1]` | O(1) |

## Pitfalls
- Check `len(st) == 0` before reading the top, or the index panics.
- The final check matters: a non-empty stack at the end means unmatched openers.
- Use `rune` when the input may hold non-ASCII characters; use `byte` for ASCII-only input.

## Recall
Why is a slice a good stack in Go?

<details><summary>Answer</summary>

`append` pushes at the end in amortised O(1), and `st[:len(st)-1]` pops from the end in O(1). Both work on the same slice, so no extra type is needed.
</details>
