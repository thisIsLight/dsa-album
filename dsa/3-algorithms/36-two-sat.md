# 36 2-SAT
Status: `new`
Tags: graph, SCC
Group: Graphs > Connectivity and flow
Book ref: ch. 17.2
Java tool: [Graph](../2-data-structures/12-graph.md), [Strongly connected components](35-scc-kosaraju.md)

## Objectives
- **Objective 1: decide if a set of two-literal clauses can all be true**.
- **Objective 2: build an assignment** that satisfies all clauses when one exists.
- **Objective 3: turn yes/no constraints into implications**, such as "if A then not B".

| # | Problem | Objective |
|---|---|---|
| 1 | Satisfiability of a formula with pairs of clauses (drill) | 1 |
| 2 | Parallel Courses III type of pair constraints (drill) | 1 |
| 3 | Team assignments with forbidden pairs (drill) | 2 |
| 4 | Seating plans where two people must or must not sit together (drill) | 3 |

## Idea
Each clause `(a OR b)` says "if not a then b" and "if not b then a". Add those two implications as edges between literals. The formula is unsatisfiable exactly when some variable and its negation sit in the same strongly connected component. Otherwise, process components in reverse topological order and set each literal true when its component comes later.

## Real-life usage
- Configuration checks: each rule links two settings, for example "feature A on or feature B on".
- Scheduling with two-option choices: each job runs in slot 1 or slot 2, with pairwise conflicts.
- Verifying pairwise compatibility in product bundles, where each option excludes some others.
- Puzzle solvers for logic grids built from binary choices.

## Why it works
If `x` and `not x` are in the same component, there is a path `x → not x` and a path `not x → x`. Then `x` must be false and true at once, which is a contradiction. If no such pair exists, the component graph is a DAG, and choosing the literal whose component is later in topological order never breaks an implication, because every implication from a true literal ends in a true literal.

## Limits
- Only two literals per clause. Three-literal clauses (3-SAT) are NP-hard.
- The graph has `2n` nodes and `2m` edges, so large formulas are still linear, but the modelling is the real work.
- Assumes the clauses are fixed. Adding clauses one at a time needs incremental methods.

## Complexity
| Item | Cost |
|---|---|
| Time | O(n + m) for n variables and m clauses |
| Space | O(n + m) |

## Implementation
```java
import java.util.*;

final class TwoSat {
    // Variable i is node 2i (true) and 2i+1 (false). Negation of node x is x ^ 1.
    private final int n;
    private final List<List<Integer>> adj = new ArrayList<>();

    TwoSat(int variables) {
        this.n = variables;
        for (int i = 0; i < 2 * n; i++) adj.add(new ArrayList<>());
    }

    // literal: variable index with sign. Use lit(i, true) or lit(i, false).
    static int lit(int var, boolean value) { return 2 * var + (value ? 0 : 1); }

    // add clause (a OR b)
    void addClause(int a, int b) {
        adj.get(a ^ 1).add(b);   // not a -> b
        adj.get(b ^ 1).add(a);   // not b -> a
    }

    // returns assignment (value[var]) or null if unsatisfiable
    boolean[] solve() {
        int[] comp = Kosaraju.scc(2 * n, adj);
        for (int i = 0; i < n; i++) {
            if (comp[2 * i] == comp[2 * i + 1]) return null;
        }
        // Kosaraju labels components in topological order of the condensed DAG:
        // label 0 is a source. Set a literal true when its component comes later,
        // which is the larger label.
        boolean[] value = new boolean[n];
        for (int i = 0; i < n; i++) {
            value[i] = comp[2 * i] > comp[2 * i + 1];
        }
        return value;
    }
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Clause with literal forced | add `(a OR a)`, which adds `not a → a` | force a variable true |
| Implication only | add `a → b` as `(not a OR b)` | "if a then b" rules |
| Counting solutions | not possible in general (counting is hard) | not supported |
| 3-SAT | not polynomial | use search with pruning |

## Pitfalls
- Forgetting the second implication. Each clause gives two edges.
- Checking only one of the two literals of a variable for contradiction.
- Assuming the assignment is unique. Many assignments may satisfy the formula.

## Recall
<details><summary>Answer</summary>

Why is `x` and `not x` in one component a proof of unsatisfiability? It gives paths `x → not x` and `not x → x`, so any assignment would have to set `x` both true and false.
</details>
