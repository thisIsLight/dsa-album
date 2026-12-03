# 5b. Constraints, talk-through, edge cases
Status: `new`

## Constraint → complexity map
Read the input limits first. They tell you the complexity you need.

| n (input size) | Target time | Likely technique |
|---|---|---|
| n ≤ 10 | O(n!) or O(2ⁿ) | brute force, permutations |
| n ≤ 20 | O(2ⁿ) | bitmask, backtracking |
| n ≤ 500 | O(n³) | interval DP, Floyd-Warshall |
| n ≤ 5·10³ | O(n²) | 2D DP, nested loops |
| n ≤ 10⁵ or 10⁶ | O(n log n) or O(n) | sort, heap, binary search, hash map |
| n ≤ 10¹⁸ | O(log n) or O(√n) | binary search on answer, math |

Value limits matter too: values up to 10⁹ with sums over n = 10⁵ need `long`.

## Talk-through script
1. **Clarify:** input types, empty input, duplicates, negatives, size limits, return format.
2. **Example:** write one example by hand, plus one edge case.
3. **Brute force:** say it, with complexity. Name what makes it slow.
4. **Optimize:** name the pattern (see signal → technique). Explain the key insight in one sentence.
5. **Code:** narrate the invariant and the loop bounds.
6. **Dry run:** trace the example through the code line by line.
7. **Edge cases:** check the list below.
8. **Complexity:** state time and space, with the reason.

## Edge-case checklist
- [ ] Empty input or `null`
- [ ] One element
- [ ] All elements equal
- [ ] Duplicates
- [ ] Negative numbers
- [ ] Zero
- [ ] Maximum and minimum `int` values (overflow)
- [ ] Target not present
- [ ] Disconnected graph or single node
- [ ] Off-by-one at both ends of the array or string

## Recall
<details><summary>Answer</summary>

For n = 2·10⁵ with a required answer, what complexity do you aim for? O(n log n) or O(n). O(n²) would be about 4·10¹⁰ operations, too slow.
</details>
