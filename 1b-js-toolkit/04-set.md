# 04 Set
Status: `new`

## Objectives
- **Objective 1: test membership** in O(1).
- **Objective 2: remove duplicates** from a list.
- **Objective 3: track visited states** in search, such as cells or pairs.

```
Set
├── Obj 1: membership  → s.has(x)
├── Obj 2: dedupe      → [...new Set(arr)]
└── Obj 3: visited     → s.add(key), key is a number or a string
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Contains Duplicate (217) | 2 |
| 2 | Longest Consecutive Sequence (128) | 1 |
| 3 | Number of Islands (200), visited cells | 3 |

## Triggers
- Need "have I seen this?" → `Set`
- Need unique values → `new Set(arr)`
- Visited set on a grid → key `r * COLS + c`

## Visual
```
set = new Set([3, 1, 3])   → {3, 1}  (size 2, insertion order kept)
set.has(1) → true   set.has(2) → false
```

## Code template
```js
const seen = new Set();
for (const x of nums) {
  if (seen.has(x)) return true;
  seen.add(x);
}

const unique = [...new Set(nums)];

// Pair keys: use a string or a numeric key
const visited = new Set();
const key = `${r},${c}`;          // or r * COLS + c for numbers
if (!visited.has(key)) visited.add(key);

// Longest run: start only at the first value of a run
for (const x of set) {
  if (!set.has(x - 1)) {
    let len = 1;
    while (set.has(x + len)) len++;
  }
}
```

## Complexity
| Operation | Time |
|---|---|
| `add`, `has`, `delete` | O(1) average |
| build from array of n | O(n) |

## Pitfalls
- Arrays are compared by identity, so `new Set([[1, 2]]).has([1, 2])` is false. Use a string or number key.
- `Set` holds values, not counts. Use `Map` when you need how many times.
- Convert back with `[...set]`, not `set.length`. Sets use `size`.

## Recall
How do you test whether the pair (2, 3) is already visited with a Set?

<details><summary>Answer</summary>

Build a key such as `` `${2},${3}` `` or the number `2 * COLS + 3`, then check `visited.has(key)`. A pair array is a new object every time, so `has([2, 3])` never matches a stored array.
</details>
