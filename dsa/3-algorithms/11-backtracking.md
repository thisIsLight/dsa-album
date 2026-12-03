# 11 Backtracking
Status: `new`

## Objectives
- **Objective 1: generate all subsets or combinations**: order does not matter, so start each step at the current index.
- **Objective 2: generate all permutations**: order matters, so track which elements are used.
- **Objective 3: satisfy constraints with pruning**: place pieces, and abandon a branch as soon as a rule breaks.
- **Objective 4: enumerate valid partitions or paths** through a string or grid.

```
Backtracking
├── Obj 1: subsets / combinations → loop from start index, recurse with i + 1
├── Obj 2: permutations           → used[] array, loop over all unused elements
├── Obj 3: constraints + pruning  → check legality before choosing, undo on failure
└── Obj 4: partitions / paths     → cut the string or walk the grid, mark visited
```

| # | Problem | Objective |
|---|---|---|
| 1 | Subsets (78) | 1 |
| 2 | Combination Sum (39) | 1 |
| 3 | Permutations (46) | 2 |
| 4 | N-Queens (51) | 3 |
| 5 | Sudoku Solver (37) | 3 |
| 6 | Palindrome Partitioning (131) | 4 |
| 7 | Word Search (79) | 4 |

## Triggers
- All permutations, combinations, subsets → backtracking
- Constraint placement (N-Queens, Sudoku) → backtracking
- Search space is exponential but pruning helps → backtracking

## Visual
```
subsets of [1, 2, 3]: decision tree (include / exclude each element)

                     []
             /                \
          [1]                  []
        /     \              /     \
     [1,2]    [1]          [2]      []
     /   \    /   \        /  \     /  \
 [1,2,3][1,2][1,3] [1]   [2,3][2] [3]  []
```

## Java template
```java
List<List<Integer>> res = new ArrayList<>();
void dfs(int[] nums, int start, List<Integer> path, List<List<Integer>> res) {
    res.add(new ArrayList<>(path));                  // copy current state
    for (int i = start; i < nums.length; i++) {
        path.add(nums[i]);                           // choose
        dfs(nums, i + 1, path, res);                 // explore
        path.remove(path.size() - 1);                // un-choose
    }
}
```

## Complexity
Subsets: O(2ⁿ) outputs, O(n·2ⁿ) time. Permutations: O(n·n!). Space O(depth) for recursion plus output.

## Pitfalls
- Adding `path` instead of `new ArrayList<>(path)` stores a reference that later changes.
- Forgetting to undo the choice.
- Duplicates in input: sort first, skip `nums[i] == nums[i-1]` when `i > start`.

## Recall
<details><summary>Answer</summary>

What is the pattern inside the loop, in order? Choose (add), explore (recurse), un-choose (remove).
</details>
