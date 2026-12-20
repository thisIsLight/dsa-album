# 20 Backtracking
Status: `new`
Tags: search, backtracking, combinatorics
Group: Recursion and search
Book ref: ch. 5.1–5.4

## Objectives
- **Objective 1: generate subsets and combinations**: order does not matter, so each step starts at the current index.
- **Objective 2: generate permutations**: order matters, so track which elements are used.
- **Objective 3: satisfy constraints with pruning**: place pieces and abandon a branch as soon as a rule breaks.
- **Objective 4: enumerate partitions or paths** through a string or grid.

| # | Problem | Objective |
|---|---|---|
| 1 | Subsets (78) | 1 |
| 2 | Combination Sum (39) | 1 |
| 3 | Permutations (46) | 2 |
| 4 | N-Queens (51) | 3 |
| 5 | Sudoku Solver (37) | 3 |
| 6 | Palindrome Partitioning (131) | 4 |
| 7 | Word Search (79) | 4 |

## Idea
Build a solution one choice at a time. Before each choice, check whether it can still lead to a valid answer. If it cannot, skip it. After exploring a choice, undo it so the next choice starts from the same state. Backtracking is a depth-first walk of the decision tree that skips dead branches.

## Real-life usage
- Scheduling with constraints: assigning staff to shifts with rules about rest and skills.
- Configuration search: choosing software options that satisfy compatibility rules.
- Puzzle solvers and validators, such as sudoku or crosswords.
- Generating all valid combinations for testing, such as all ways to split a bill.

## Why it works
The search visits every candidate solution unless a rule rules it out early. Correctness follows because each full path in the tree is one candidate, and undoing a choice restores the exact state. Pruning only removes branches that provably contain no valid solution, so no answer is lost.

## Limits
- The search space is exponential. Subsets are 2ⁿ, permutations are n!. Pruning helps, but the worst case is still exponential.
- Output can be huge. Counting solutions may be feasible when listing them is not.
- Very deep recursion is possible on large boards or strings.

## Complexity
| Item | Cost |
|---|---|
| Subsets | O(n · 2ⁿ) |
| Permutations | O(n · n!) |
| Space | O(depth) for recursion, plus the answer |

## Implementation
```java
// All subsets: each step either starts a choice at index i or stops
static List<List<Integer>> subsets(int[] nums) {
    List<List<Integer>> res = new ArrayList<>();
    dfs(nums, 0, new ArrayList<>(), res);
    return res;
}
static void dfs(int[] nums, int start, List<Integer> path, List<List<Integer>> res) {
    res.add(new ArrayList<>(path));                 // copy the current state
    for (int i = start; i < nums.length; i++) {
        path.add(nums[i]);                          // choose
        dfs(nums, i + 1, path, res);                // explore
        path.remove(path.size() - 1);               // undo
    }
}

// Permutations: track which indices are used
static void permute(int[] nums, boolean[] used, List<Integer> path, List<List<Integer>> res) {
    if (path.size() == nums.length) { res.add(new ArrayList<>(path)); return; }
    for (int i = 0; i < nums.length; i++) {
        if (used[i]) continue;
        used[i] = true;
        path.add(nums[i]);
        permute(nums, used, path, res);
        path.remove(path.size() - 1);
        used[i] = false;
    }
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Combinations with reuse | recurse with `i`, not `i + 1` | Combination Sum |
| Duplicates in input | sort, skip `nums[i] == nums[i-1]` when `i > start` | Subsets II, Permutations II |
| Constraint pruning | check legality before choosing | N-Queens, Sudoku |
| Path search in a grid | mark cells visited, unmark on return | Word Search |
| Partition of a string | cut at each position, recurse on the rest | Palindrome Partitioning |

## Pitfalls
- Adding `path` instead of `new ArrayList<>(path)` stores a reference that later changes.
- Forgetting to undo a choice. The next branch then starts from a dirty state.
- Duplicates in input produce duplicate answers unless you skip them.

## Recall
<details><summary>Answer</summary>

What is the pattern inside the loop, in order? Choose, explore, undo.
</details>
