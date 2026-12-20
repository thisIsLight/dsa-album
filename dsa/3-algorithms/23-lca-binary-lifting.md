# 23 Lowest common ancestor and binary lifting
Status: `new`
Tags: tree, LCA
Group: Trees
Book ref: ch. 16.3, 18.1, 18.3
Java tool: [Tree](../2-data-structures/07-tree.md), [Binary tree](../2-data-structures/08-binary-tree.md)

## Objectives
- **Objective 1: jump to the k-th ancestor** in O(log n) after O(n log n) preprocessing.
- **Objective 2: find the lowest common ancestor** of two nodes in O(log n) per query.
- **Objective 3: compute distances in a tree** from depths and the LCA.

| # | Problem | Objective |
|---|---|---|
| 1 | Lowest Common Ancestor of a Binary Tree (236) | 2 (single query, simpler method) |
| 2 | Kth Ancestor of a Tree Node (1483) | 1 |
| 3 | Distance Between Nodes in a Tree (drill) | 3 |
| 4 | Count Nodes on Path Between Two Nodes (drill) | 2 |

## Idea
Precompute `up[j][v]`, the node `2^j` steps above `v`. Any `k` is a sum of powers of two, so the k-th ancestor is a few jumps. For the LCA, first lift the deeper node to the same depth as the other, then lift both together by the largest powers that keep them apart. The point where they meet is the answer.

## Real-life usage
- Permission inheritance in folder trees: "does this user inherit access from the nearest common folder?"
- Network routing trees: the first shared router of two hosts.
- Version control: the common ancestor of two commits, which decides a merge base.
- Organisation charts: the lowest manager shared by two employees.

## Why it works
Any number of steps `k` splits into powers of two, so `up[j]` jumps compose. For the LCA, once both nodes are at equal depth, if their `2^j` ancestors differ, the LCA is still strictly above them, so it is safe to jump both. Going from the largest `j` down makes the search exact: after the loop the two nodes are children of the LCA, and one more step gives it.

## Limits
- Memory O(n log n) for the table. For n = 10⁶ and 20 levels this is 20 million integers.
- Static trees only. Changing the tree means rebuilding the table, unless you use link-cut trees (out of scope here).
- Needs a root and a parent array from a DFS or BFS. Recursion depth can overflow; use BFS order.

## Complexity
| Item | Cost |
|---|---|
| Preprocessing | O(n log n) time and space |
| k-th ancestor | O(log k) |
| LCA query | O(log n) |

## Implementation
```java
import java.util.*;

final class BinaryLifting {
    private static final int LOG = 20;      // 2^20 > 10^6
    private final int[][] up;
    private final int[] depth;

    // adj: undirected adjacency list; root = 0; n nodes
    BinaryLifting(int n, List<List<Integer>> adj) {
        up = new int[LOG][n];
        depth = new int[n];
        int[] order = new int[n];
        boolean[] seen = new boolean[n];
        int head = 0, tail = 0;
        order[tail++] = 0;
        seen[0] = true;
        up[0][0] = 0;                        // root's parent is itself
        while (head < tail) {
            int u = order[head++];
            for (int v : adj.get(u)) {
                if (!seen[v]) {
                    seen[v] = true;
                    up[0][v] = u;
                    depth[v] = depth[u] + 1;
                    order[tail++] = v;
                }
            }
        }
        for (int j = 1; j < LOG; j++)
            for (int v = 0; v < n; v++)
                up[j][v] = up[j - 1][up[j - 1][v]];
    }

    // k-th ancestor of v (k steps up). Returns root if k is too large.
    int kthAncestor(int v, int k) {
        for (int j = 0; (k >> j) > 0; j++) {
            if (((k >> j) & 1) == 1) v = up[j][v];
        }
        return v;
    }

    int lca(int a, int b) {
        if (depth[a] < depth[b]) { int t = a; a = b; b = t; }
        a = kthAncestor(a, depth[a] - depth[b]);     // equal depth now
        if (a == b) return a;
        for (int j = LOG - 1; j >= 0; j--) {
            if (up[j][a] != up[j][b]) {
                a = up[j][a];
                b = up[j][b];
            }
        }
        return up[0][a];
    }

    int distance(int a, int b) {
        return depth[a] + depth[b] - 2 * depth[lca(a, b)];
    }
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Euler tour and RMQ | LCA as a range-minimum on depths | O(1) LCA queries, O(n log n) build |
| Tarjan offline LCA | union-find over a DFS, answer all queries at once | many queries known in advance |
| Weighted distance | store cumulative weight to root | edge lengths matter |
| Path aggregate | store max or sum along jumps | max edge on a path |

## Pitfalls
- Lifting the nodes before equalising depths. Equalise first.
- Using `up[0][root] = -1` and then indexing with it. Set it to the root itself.
- Forgetting that `k` may exceed the depth. Clamp it or check the result.

## Recall
<details><summary>Answer</summary>

Why is it safe to jump both nodes when their `2^j` ancestors differ? If they differ at that level, the LCA lies strictly above that ancestor, so both nodes can move up that far without passing the LCA.
</details>
