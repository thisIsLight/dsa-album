# 03 Maps
Status: `new`

## Objectives
- **Objective 1: count frequencies** with a zero value that needs no setup.
- **Objective 2: find an earlier index** for a value, as in Two Sum.
- **Objective 3: group items** under a key, as in anagram groups.

```
Maps
├── Obj 1: frequency    → m[k]++ works on a missing key (zero value 0)
├── Obj 2: index lookup → v, ok := m[k] tells you if k exists
└── Obj 3: grouping     → m[key] = append(m[key], item)
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Two Sum (1), value to index | 2 |
| 2 | Group Anagrams (49), sorted key to list | 3 |
| 3 | Top K Frequent Elements (347), counts | 1 |

## Triggers
- Need counts → `map[K]int` and `m[k]++`
- Need to know if seen, and where → `v, ok := m[k]`
- Pair or grid cell as key → struct `Point{r, c}` or an encoded int

## Visual
```
nums = [2, 7, 11, 15], target 9
i=0  seen: {}        2 needs 7 → not yet
i=1  seen: {2:0}     7 needs 2 → found at index 0
```

## Code template
```go
freq := make(map[int]int)
for _, x := range nums {
    freq[x]++                        // missing key starts at 0
}

// Two Sum
seen := make(map[int]int)
for i, x := range nums {
    if j, ok := seen[target-x]; ok {
        return []int{j, i}
    }
    seen[x] = i
}

// Grouping
groups := make(map[string][]string)
for _, w := range words {
    b := []byte(w)
    sort.Slice(b, func(i, j int) bool { return b[i] < b[j] })
    key := string(b)
    groups[key] = append(groups[key], w)
}

// Iterate: order is random, sort if you need order
for k, v := range freq { _, _ = k, v }
```

## Complexity
| Operation | Time |
|---|---|
| `m[k]`, `m[k] = v`, `delete` | O(1) average |
| `range` over all entries | O(n) |

## Pitfalls
- Writing to a nil map panics. Create it with `make` or a literal first. Reading a nil map is fine.
- Map iteration order is random on purpose. Sort the keys if the output must be stable.
- You cannot take the address of a map value (`&m[k]` does not compile). Read, change, write back.
- Slices cannot be keys. Convert to a string, or use an array such as `[26]int`.

## Recall
Why is `freq[x]++` safe on a map that has never seen `x`?

<details><summary>Answer</summary>

When a key is missing, a map read returns the zero value of the value type. For `map[int]int` that is 0, so `freq[x]++` reads 0, adds 1 and stores 1. You never need an `if` to initialise the count.
</details>
