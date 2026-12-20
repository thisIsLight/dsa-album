# 29 Bipartite check
Status: `new`
Tags: graph, search
Group: Graphs > Traversal
Book ref: ch. 11.1, 12.3
Java tool: [Graph](../2-data-structures/12-graph.md), [DFS and BFS](25-dfs-bfs.md)

## Objectives
- **Objective 1: decide if a graph can be 2-coloured** so no edge joins two nodes of the same colour.
- **Objective 2: split nodes into two teams** that only compete across the split.
- **Objective 3: recognise bipartite structure** in a problem statement (two groups, edges only between them).

| # | Problem | Objective |
|---|---|---|
| 1 | Is Graph Bipartite? (785) | 1 |
| 2 | Possible Bipartition (886) | 2 |
| 3 | Find Eventual Safe States (802) | 1 (colouring of a directed graph) |
| 4 | Minimum Score of a Path Between Two Cities (2492) | 3 (component check) |

## Idea
Colour a starting node blue, its neighbours red, their neighbours blue, and so on. A conflict is two adjacent nodes with the same colour. If no conflict appears in any component, the graph is bipartite. With only two colours, the colour of one node fixes the colour of its whole component, so one start per component is enough.

## Real-life usage
- Matching problems: jobs to workers, students to projects, where each edge is a valid pairing.
- Conflict-free scheduling with two slots: two tasks that cannot run together form an edge.
- Two-team assignment: players who must not be on the same team are adjacent.
- Checking for odd cycles in networks that must be two-layered (for example, a client and server layer).

## Why it works
A graph is bipartite exactly when it has no odd-length cycle. Walking a path, the colour flips at every edge, so an odd cycle would have to flip back to its start colour after an odd number of flips, which is impossible. The BFS or DFS colouring either succeeds or finds a conflict edge, and that edge together with the search tree shows an odd cycle.

## Limits
- Only works for two colours. Three-colouring is NP-hard in general, so there is no efficient general check.
- Assumes an undirected graph. For directed graphs, check the underlying undirected graph.
- Recursive DFS can overflow on deep graphs. BFS avoids this.

## Complexity
| Item | Cost |
|---|---|
| Time | O(n + m) |
| Space | O(n) |

## Implementation
```java
import java.util.*;

final class BipartiteCheck {
    // adj is a symmetric adjacency list. Returns true if bipartite.
    static boolean isBipartite(int n, List<List<Integer>> adj) {
        int[] colour = new int[n];              // 0 = uncoloured, 1 = A, 2 = B
        Arrays.fill(colour, 0);
        ArrayDeque<Integer> queue = new ArrayDeque<>();
        for (int s = 0; s < n; s++) {
            if (colour[s] != 0) continue;
            colour[s] = 1;
            queue.add(s);
            while (!queue.isEmpty()) {
                int u = queue.poll();
                for (int v : adj.get(u)) {
                    if (colour[v] == 0) {
                        colour[v] = 3 - colour[u];   // flip 1 <-> 2
                        queue.add(v);
                    } else if (colour[v] == colour[u]) {
                        return false;                // same colour on an edge
                    }
                }
            }
        }
        return true;
    }
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Return the split | return `colour` on success | you need the two teams |
| Odd cycle witness | on conflict, walk BFS parents back to the LCA | you need the proof |
| Union-find with parity | store parity to parent; conflict if same root and same parity | edges arrive one by one |
| Directed input | ignore direction, add both ways | checking the underlying graph |

## Pitfalls
- Starting only once. Disconnected graphs need one start per component.
- Forgetting that a self-loop (`u` adjacent to `u`) is an odd cycle, so the graph is not bipartite.
- Using the wrong number of colours. Two colours only.

## Recall
<details><summary>Answer</summary>

Why does one starting colour decide a whole component? Each edge flips the colour, so every node's colour is fixed by its distance parity from the start. Choosing the other start colour just swaps all colours, so the check gives the same answer.
</details>
