# 03 Map
Status: `new`

## Objectives
- **Objective 1: count frequencies** of any key type.
- **Objective 2: find an earlier index** for a value, as in Two Sum.
- **Objective 3: group items** under a key, as in anagram groups.

```
Map
├── Obj 1: frequency    → m.set(k, (m.get(k) ?? 0) + 1)
├── Obj 2: index lookup → m.has(k), m.get(k) gives the stored index
└── Obj 3: grouping     → m.get(k) returns an array; push into it
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Two Sum (1), value to index | 2 |
| 2 | Group Anagrams (49), sorted key to list | 3 |
| 3 | Top K Frequent Elements (347), counts | 1 |

## Triggers
- Need to find something seen before, by value → `Map` value to index
- Need counts → `Map` with `?? 0`
- Key is a pair or a grid cell → numeric key `r * COLS + c`, or a string `${r},${c}`

## Visual
```
nums = [2, 7, 11, 15], target 9
i=0  seen: {}        2 needs 7 → not yet
i=1  seen: {2:0}     7 needs 2 → found at 0
```

## Code template
```js
// Frequency count
const freq = new Map();
for (const x of nums) freq.set(x, (freq.get(x) ?? 0) + 1);

// Two Sum: value to index
const seen = new Map();
for (let i = 0; i < nums.length; i++) {
  const need = target - nums[i];
  if (seen.has(need)) return [seen.get(need), i];
  seen.set(nums[i], i);
}

// Grouping
const groups = new Map();
for (const w of words) {
  const key = [...w].sort().join('');
  if (!groups.has(key)) groups.set(key, []);
  groups.get(key).push(w);
}

// Iterate
for (const [k, v] of freq) { /* k, v */ }
```

## Complexity
| Operation | Time |
|---|---|
| `get`, `set`, `has`, `delete` | O(1) average |
| iterate all entries | O(n) |
| sort entries by count | O(n log n) |

## Pitfalls
- `map.get(k)` on a missing key returns `undefined`, not 0. Use `?? 0`.
- Plain objects `{}` turn keys into strings and inherit names like `constructor`. Use `Map` for general keys.
- Two arrays with the same contents are different keys. Convert them to a string or a number first.
- Map keeps insertion order. Do not rely on it for sorted output; sort explicitly.

## Recall
Why does a plain object make a poor frequency map, and what do you use instead?

<details><summary>Answer</summary>

Object keys are always strings, so `1` and `"1"` collide, and built-in names such as `constructor` exist on every object. A `Map` accepts any key type with no collisions. Use `new Map()` with `get`, `set` and `has`.
</details>
