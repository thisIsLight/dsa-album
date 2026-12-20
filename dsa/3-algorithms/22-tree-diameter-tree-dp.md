# 22 Tree diameter and tree DP
Status: `new`
Tags: tree, DP
Group: Trees
Book ref: ch. 14.1–14.3
Java tool: [Tree](../2-data-structures/07-tree.md), [Binary tree](../2-data-structures/08-binary-tree.md)

## Objectives
- **Objective 1: compute the diameter** (longest path) of a tree in O(n).
- **Objective 2: compute a value for every subtree** bottom-up (sizes, heights, best path through a node).
- **Objective 3: compute the longest path from every node** with a second, top-down pass (rerooting).

| # | Problem | Objective |
|---|---|---|
| 1 | Tree Diameter (LeetCode premium drill) | 1 |
| 2 | Diameter of Binary Tree (543) | 1 |
| 3 | Binary Tree Maximum Path Sum (124) | 2 |
| 4 | Sum of Distances in Tree (834) | 3 |

## Idea
Root the tree anywhere. Every path has a highest node, the one closest to the root. So compute, for each node, the deepest path below it (`toLeaf`), and the best path whose top is that node (`maxLength`). The best `maxLength` over all nodes is the diameter. For every node, `maxLength` uses the two deepest children.

## Real-life usage
- Network latency: the diameter of a tree-shaped network is the worst-case hop count between any two machines.
- Organisation charts or file trees: the deepest chain of reporting or nesting.
- Bounding work in tree-shaped data: a diameter tells how far information must travel.
- Rerooting (all longest paths) appears in center-of-tree problems, such as placing a single server to minimise the farthest client.

## Why it works
Every path in a rooted tree has a unique top node. A path with top `x` joins two downward paths from `x` through two different children, or ends at `x`. Its length is `toLeaf(a) + toLeaf(b) + 2` for the two best children, so taking the maximum per node covers every path exactly once. For rerooting, a path from `x` either goes down into a child or goes up through the parent. The up direction is one more than the best path from the parent that does not return into `x`. Keeping the best two directions per node makes this work.

## Limits
- Recursion depth equals tree height. A chain of 10⁵ nodes needs an iterative order or a larger stack.
- Works only for trees (no cycles). For general graphs, use the double-BFS trick only when weights are non-negative and the graph is a tree.
- Rerooting needs care with the "exclude this child" rule, or results are wrong on paths.

## Complexity
| Item | Cost |
|---|---|
| Diameter | O(n) time, O(h) stack |
| All longest paths (rerooting) | O(n) time |

## Implementation
```java
import java.util.*;

final class TreeDp {
    private final List<List<Integer>> adj;
    private int diameter = 0;

    TreeDp(int n, List<List<Integer>> adj) {
        this.adj = adj;
    }

    // Diameter in edges. Root is node 0. Returns the length of the longest path.
    int diameter() {
        toLeaf(0, -1);
        return diameter;
    }

    // returns the longest downward path length from u
    private int toLeaf(int u, int parent) {
        int best1 = 0, best2 = 0;           // two deepest child branches
        for (int v : adj.get(u)) {
            if (v == parent) continue;
            int down = toLeaf(v, u) + 1;
            if (down > best1) { best2 = best1; best1 = down; }
            else if (down > best2) { best2 = down; }
        }
        diameter = Math.max(diameter, best1 + best2);
        return best1;
    }

    // Longest path starting at each node (rerooting). Returns best[u].
    static int[] longestFromEach(int n, List<List<Integer>> adj) {
        int[] down1 = new int[n], down2 = new int[n], up = new int[n];
        int[] parent = new int[n];
        int[] order = new int[n];
        // iterative BFS order from root 0
        Arrays.fill(parent, -1);
        int head = 0, tail = 0;
        order[tail++] = 0;
        boolean[] seen = new boolean[n];
        seen[0] = true;
        while (head < tail) {
            int u = order[head++];
            for (int v : adj.get(u)) {
                if (!seen[v]) {
                    seen[v] = true;
                    parent[v] = u;
                    order[tail++] = v;
                }
            }
        }
        // bottom-up: best two downward depths
        for (int i = n - 1; i >= 0; i--) {
            int u = order[i];
            for (int v : adj.get(u)) {
                if (v == parent[u]) continue;
                int d = down1[v] + 1;
                if (d > down1[u]) { down2[u] = down1[u]; down1[u] = d; }
                else if (d > down2[u]) { down2[u] = d; }
            }
        }
        // top-down: up[v] = best path from v going through its parent
        for (int i = 0; i < n; i++) {
            int u = order[i];
            for (int v : adj.get(u)) {
                if (v == parent[u]) continue;
                int viaParent = (down1[u] == down1[v] + 1) ? down2[u] : down1[u];
                up[v] = 1 + Math.max(up[u], viaParent);
            }
        }
        int[] best = new int[n];
        for (int u = 0; u < n; u++) best[u] = Math.max(down1[u], up[u]);
        return best;
    }
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Diameter with path | track the two endpoint nodes | need the path itself |
| Tree DP, subtree sizes | return subtree size, sum children | sizes, counts per subtree |
| Max path sum | node values, drop negative branches | Binary Tree Maximum Path Sum |
| Centre of the tree | middle of the diameter path | placing one central server |

## Pitfalls
- Using `best1 + best2` when the tree has one child. Use 0 as the default.
- Mixing up `up` and `down` directions in rerooting.
- Counting the diameter in nodes when the problem counts edges. Subtract one.

## Recall
<details><summary>Answer</summary>

Why is the diameter `best1 + best2` at each node? Every path has a top node, and the best path with that top joins the two deepest downward branches through different children. Using the same child twice would not be a path.
</details>
