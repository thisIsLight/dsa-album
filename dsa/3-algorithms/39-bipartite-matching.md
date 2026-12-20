# 39 Bipartite matching
Status: `new`
Tags: graph, matching
Group: Graphs > Connectivity and flow
Book ref: ch. 20.3, 20.4
Java tool: [Graph](../2-data-structures/12-graph.md), [DFS and BFS](25-dfs-bfs.md)

## Objectives
- **Objective 1: find the largest set of pairs** where each left node and each right node is used at most once.
- **Objective 2: find a matching that covers every left node** (or prove none exists with Hall's condition).
- **Objective 3: use the same idea for minimum path covers in a DAG**.

| # | Problem | Objective |
|---|---|---|
| 1 | Maximum Bipartite Matching (classic drill) | 1 |
| 2 | Bipartite Matching in a grid (drill) | 1 |
| 3 | Minimum Number of Taxis (drill) | 2 |
| 4 | Minimum Path Cover in a DAG (drill) | 3 |

## Idea
Augmenting paths. Start with no pairs. Look for a path that starts at an unmatched left node, goes to a right node, and alternates between unmatched and matched edges, ending at an unmatched right node. Flip the path: its unmatched edges become matched and its matched edges become unmatched. The matching grows by one. Stop when no augmenting path exists.

## Real-life usage
- Assigning tasks to workers, one task per worker, where only some pairs are qualified.
- Matching students to project slots or dorm rooms.
- Pairing donors and recipients where compatibility is a bipartite relation.
- Path covers in task graphs: the fewest chains of tasks that cover every task.

## Why it works
An augmenting path increases the matching by exactly one, and a matching with no augmenting path is maximum. The reason is Berge's theorem: if the current matching `M` is not maximum, the symmetric difference of `M` and a larger matching contains an augmenting path relative to `M`. So if no augmenting path exists, no larger matching exists.

## Limits
- Kuhn's algorithm (below) is O(V · E). Hopcroft-Karp is O(E √V) and needed for very large inputs.
- Only bipartite graphs have this simple form. General graphs need Edmonds' blossom algorithm, which is more complex.
- Hall's condition tells you whether a left-perfect matching exists, but finding it still needs matching.

## Complexity
| Item | Cost |
|---|---|
| Kuhn's algorithm | O(V · E) |
| Hopcroft-Karp | O(E √V) |

## Implementation
```java
import java.util.*;

final class KuhnMatching {
    private final int left, right;
    private final List<List<Integer>> adj;  // left node -> right neighbours
    private final int[] matchRight;        // right node -> left node, or -1
    private final int[] matchLeft;         // left node -> right node, or -1
    private boolean[] visited;

    KuhnMatching(int left, int right, List<List<Integer>> adj) {
        this.left = left;
        this.right = right;
        this.adj = adj;
        matchRight = new int[right];
        matchLeft = new int[left];
        Arrays.fill(matchRight, -1);
        Arrays.fill(matchLeft, -1);
    }

    // returns the size of a maximum matching
    int maxMatching() {
        int result = 0;
        for (int u = 0; u < left; u++) {
            visited = new boolean[right];
            if (tryAugment(u)) result++;
        }
        return result;
    }

    private boolean tryAugment(int u) {
        for (int v : adj.get(u)) {
            if (visited[v]) continue;
            visited[v] = true;
            // v is free, or its partner can be moved to another right node
            if (matchRight[v] == -1 || tryAugment(matchRight[v])) {
                matchRight[v] = u;
                matchLeft[u] = v;
                return true;
            }
        }
        return false;
    }

    int matchOfLeft(int u) { return matchLeft[u]; }
}
```

For large graphs, replace `tryAugment` with a BFS-based Hopcroft-Karp. The recursion depth can reach the number of left nodes, so for very large inputs use an iterative search.

## Variants
| Variant | Change | When to use |
|---|---|---|
| Hopcroft-Karp | BFS layers plus DFS phases | large graphs |
| Minimum vertex cover | König's theorem: size equals maximum matching | the smallest set of nodes covering every edge |
| Maximum independent set | complement of a minimum vertex cover | largest set with no edges between |
| Minimum path cover (DAG) | split each node into left and right copies; cover equals nodes minus matching | fewest chains covering all nodes |
| Hall's condition | check every subset of left nodes has enough neighbours | proving no perfect matching |

## Pitfalls
- Resetting `visited` inside the augment loop instead of per start node. It must reset once per left node.
- Treating the matching as unique. There may be many maximum matchings.
- Using this on non-bipartite graphs. The left-right split is required.

## Recall
<details><summary>Answer</summary>

What does an augmenting path do to the matching size? It flips the path's edges, so the number of matched pairs grows by exactly one. A matching with no augmenting path left is maximum.
</details>
