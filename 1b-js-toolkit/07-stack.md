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
└── Obj 3: iterative  → stack of states instead of recursive calls
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Valid Parentheses (20) | 1 |
| 2 | Daily Temperatures (739), monotonic | 2 |
| 3 | Evaluate Reverse Polish Notation (150) | 1 |

## Triggers
- Matching or nesting → stack
- Need the nearest previous larger or smaller value → monotonic stack
- Deep recursion risk → explicit stack loop

## Visual
```
"([])" scan:
push '('      stack: [ ( ]
push '['      stack: [ (, [ ]
']' pops '['  stack: [ ( ]     match, keep going
')' pops '('  stack: [ ]       match, empty at the end → valid
```
```
top of stack = last element of the array
```

## Code template
```js
const match = { ')': '(', ']': '[', '}': '{' };
const st = [];
for (const ch of s) {
  if (ch in match) {
    if (st.length === 0 || st.pop() !== match[ch]) return false;
  } else {
    st.push(ch);
  }
}
return st.length === 0;

// Top of stack without removing (ES2022)
const top = st.at(-1);
```

## Complexity
| Operation | Time |
|---|---|
| `push`, `pop` | O(1) amortised |
| `at(-1)` (top) | O(1) |

## Pitfalls
- `st.pop()` on an empty array returns `undefined`. Check length before comparing.
- `ch in match` checks object keys; for other key types use `Map`.
- Remember the final check: a non-empty stack at the end means unmatched openers.

## Recall
In a valid-parentheses check, why is a stack the right structure?

<details><summary>Answer</summary>

Each closer must match the most recent unmatched opener, which is the last item pushed. A stack gives that item in O(1) with `pop()`, so one pass with an array solves it.
</details>
