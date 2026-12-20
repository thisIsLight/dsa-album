# 24 Euler tour and subtree queries
Status: `new`
Tags: tree, range query
Group: Trees
Book ref: ch. 18.2
Java tool: [Tree](../2-data-structures/07-tree.md), [Fenwick tree](../2-data-structures/16-segment-fenwick.md)

## Objectives
- **Objective 1: turn each subtree into one contiguous range** with a DFS entry and exit time.
- **Objective 2: answer subtree sum queries with point updates** using a Fenwick tree or segment tree.
- **Objective 3: answer path-to-root sums** by using range updates on the same range layout.

| # | Problem | Objective |
|---|---|---|
| 1 | Sum of Values in a Subtree with updates (drill) | 1, 2 |
| 2 | Count Nodes Equal to a Value in a Subtree (drill) | 2 |
| 3 | Sum of Node Values on the Path to the Root (drill) | 3 |
| 4 | Range Sum Queries on Tree (drill) | 1 |

## Idea
Run a DFS and record the time a node is entered (`tin`) and left (`tout`). Every node in the subtree of `v` has `tin` between `tin[v]` and `tout[v]`. So a subtree is one contiguous interval of the DFS order. A Fenwick tree or segment tree over that order then answers subtree questions as range questions.

## Real-life usage
- Organisation charts: total salary or headcount under a manager, with raises as point updates.
- File systems: total size of a folder, updated as files change.
- Category trees in shops: total stock under a category.
- Permission checks: "is this node under that folder?" becomes an interval check.

## Why it works
A DFS visits a whole subtree before leaving its root. So the entries of the subtree form an unbroken block in the timer order. Each node's interval contains exactly its descendants, because a node outside the subtree is either entered before `tin[v]` or after `tout[v]`.

## Limits
- Static tree shape. Moving subtrees changes intervals, and that needs a rebuild or a link-cut tree.
- DFS recursion can overflow on deep trees. Use an iterative DFS for large inputs.
- Path-to-root sums with range updates need a difference-style Fenwick, which stores point changes and sums prefixes.

## Complexity
| Item | Cost |
|---|---|
| Build the Euler order | O(n) |
| Subtree sum query or point update | O(log n) |
| Path-to-root query with subtree update | O(log n) |

## Implementation
```java
import java.util.*;

final class SubtreeFenwick {
    private final int[] tin, tout;
    private final long[] bit;               // Fenwick over DFS order (1-indexed)
    private final int n;

    SubtreeFenwick(int n, List<List<Integer>> adj, long[] value) {
        this.n = n;
        tin = new int[n];
        tout = new int[n];
        bit = new long[n + 1];
        int[] timer = {0};
        int[] parent = new int[n];
        Arrays.fill(parent, -1);
        dfs(0, -1, adj, timer);
        for (int v = 0; v < n; v++) add(tin[v], value[v]);
    }

    // iterative DFS to avoid deep recursion
    private void dfs(int root, int p, List<List<Integer>> adj, int[] timer) {
        Deque<int[]> stack = new ArrayDeque<>();   // {node, parent, next child index}
        stack.push(new int[]{root, p, 0});
        tin[root] = ++timer[0];
        while (!stack.isEmpty()) {
            int[] top = stack.peek();
            int u = top[0];
            if (top[2] < adj.get(u).size()) {
                int v = adj.get(u).get(top[2]++);
                if (v == top[1]) continue;
                tin[v] = ++timer[0];
                stack.push(new int[]{v, u, 0});
            } else {
                tout[u] = timer[0];
                stack.pop();
            }
        }
    }

    // add delta to node v's value
    void update(int v, long delta) { add(tin[v], delta); }

    // sum of values in the subtree of v
    long subtreeSum(int v) { return prefix(tout[v]) - prefix(tin[v] - 1); }

    private void add(int i, long delta) {
        for (; i <= n; i += i & -i) bit[i] += delta;
    }

    private long prefix(int i) {
        long s = 0;
        for (; i > 0; i -= i & -i) s += bit[i];
        return s;
    }
}
```

`tout[v]` is the last timer value used inside the subtree, so the interval `[tin[v], tout[v]]` covers exactly the subtree. The DFS stores the parent inside each stack entry, so no parent array is needed.

## Variants
| Variant | Change | When to use |
|---|---|---|
| Path to root | range add on subtree, point query on node | updates raise every node below a point |
| Count by value | per-value Fenwick or offline sort | count of a value in a subtree |
| Max instead of sum | segment tree with max | subtree maximum with point updates |
| Offline counting | sort queries by time, use a BIT | many queries known in advance |

## Pitfalls
- Using `tin` as the end of the range. The end is `tout`.
- Forgetting the parent check, so the DFS walks back up.
- Recursing on a 10⁵-node chain and crashing.

## Recall
<details><summary>Answer</summary>

Why does a subtree form one contiguous block of the DFS order? The DFS finishes all of a node's descendants before it leaves the node, so their entry times fall between the node's entry and exit times.
</details>
