# 37 Euler path and circuit (Hierholzer)
Status: `new`
Tags: graph
Group: Graphs > Connectivity and flow
Book ref: ch. 19.1, 19.3
Java tool: [Graph](../2-data-structures/12-graph.md), [Stack](../2-data-structures/03-stack.md)

## Objectives
- **Objective 1: test whether an Eulerian path or circuit exists** from the degrees alone.
- **Objective 2: build the path** that uses every edge exactly once, in O(n + m).
- **Objective 3: recognise the structure** behind de Bruijn sequences and chained-string puzzles.

| # | Problem | Objective |
|---|---|---|
| 1 | Reconstruct Itinerary (332) | 2 (Eulerian path on tickets) |
| 2 | Valid Arrangement of Pairs (2097) | 1, 2 |
| 3 | Cracking the Safe (753) | 3 (de Bruijn) |
| 4 | Bridges and Königsberg check (drill) | 1 |

## Idea
An Eulerian circuit exists when every node has even degree (undirected) or equal in and out degrees (directed), and all edges lie in one connected part. A path (not circuit) allows exactly two odd nodes, where the walk starts and ends. Hierholzer builds the walk by taking edges greedily and splicing sub-circuits in whenever you get stuck, which yields the whole walk.

## Real-life usage
- Route planning for street sweepers or mail carriers who must cover every street once.
- Chaining fragments: DNA assembly from overlapping pieces is a path through overlap edges.
- Puzzle generation: de Bruijn sequences give compact combination lock or safe codes.
- Circuit testing: a single pass that exercises every connection in a wiring diagram.

## Why it works
Every node in a valid graph has equal in and out degree. Walking greedily until stuck can only get stuck at the start node, because all other nodes have a way out after entering. So the greedy walk is a closed circuit. Any node on it with unused edges starts a new sub-circuit, which can be spliced in. Splicing keeps the walk valid, and each edge is used once.

## Limits
- Existence check is a degree test plus connectivity. It does not tell you a Hamiltonian path (that is a different problem, NP-hard).
- Directed version needs connectivity among edge-carrying nodes, not all nodes.
- Output is one valid walk. There can be many.

## Complexity
| Item | Cost |
|---|---|
| Time | O(n + m) |
| Space | O(n + m) |

## Implementation
```java
import java.util.*;

final class EulerPath {
    // Directed multigraph. adj.get(u) lists edges as {v}. Returns the path as a node list,
    // or null if no Eulerian path exists.
    static List<Integer> eulerianPath(int n, List<List<Integer>> adj) {
        int[] indeg = new int[n], outdeg = new int[n];
        for (int u = 0; u < n; u++) {
            outdeg[u] = adj.get(u).size();
            for (int v : adj.get(u)) indeg[v]++;
        }
        int start = -1, odd = 0;
        for (int u = 0; u < n; u++) {
            int diff = outdeg[u] - indeg[u];
            if (diff == 1) { start = u; odd++; }
            else if (diff == -1) { odd++; }
            else if (diff != 0) return null;
        }
        if (odd > 1) return null;
        if (start == -1) {
            for (int u = 0; u < n; u++) if (outdeg[u] > 0) { start = u; break; }
        }
        if (start == -1) return new ArrayList<>();      // no edges

        // Hierholzer with an explicit stack and per-node edge pointers
        int[] ptr = new int[n];
        Deque<Integer> stack = new ArrayDeque<>();
        LinkedList<Integer> path = new LinkedList<>();
        stack.push(start);
        while (!stack.isEmpty()) {
            int u = stack.peek();
            if (ptr[u] < adj.get(u).size()) {
                stack.push(adj.get(u).get(ptr[u]++));
            } else {
                path.addFirst(stack.pop());    // finished nodes build the path backwards
            }
        }
        // connectivity: every edge must have been used
        int edges = 0;
        for (int u = 0; u < n; u++) edges += adj.get(u).size();
        return path.size() == edges + 1 ? new ArrayList<>(path) : null;
    }
}
```

The sanity check at the end catches a disconnected graph: the walk then uses fewer edges than exist.

## Variants
| Variant | Change | When to use |
|---|---|---|
| Undirected graph | degrees must all be even (circuit) or exactly two odd (path) | roads, networks without direction |
| Lexicographically smallest | sort each adjacency list before walking | Reconstruct Itinerary |
| De Bruijn sequence | nodes are (k-1)-strings, edges add one character | cyclic codes |
| Count of Euler circuits | BEST theorem, uses arborescences | counting, advanced |

## Pitfalls
- Starting from a node with no outgoing edges.
- Forgetting the connectivity check. A disconnected graph passes the degree test.
- Using recursion for long walks, which can overflow the stack.

## Recall
<details><summary>Answer</summary>

Why does a greedy walk from the start always end at the start, in a graph where every degree balances? Every other node was entered once more than it was left, so it always has an unused exit when entered. Only the start can be left stranded.
</details>
