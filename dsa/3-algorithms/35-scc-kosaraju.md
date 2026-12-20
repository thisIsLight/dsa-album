# 35 Strongly connected components (Kosaraju)
Status: `new`
Tags: graph, SCC
Group: Graphs > Connectivity and flow
Book ref: ch. 17.1
Java tool: [Graph](../2-data-structures/12-graph.md), [DFS and BFS](25-dfs-bfs.md)

## Objectives
- **Objective 1: split a directed graph into strongly connected components** in O(n + m).
- **Objective 2: condense the graph** into a DAG of components, then run DAG logic on it.
- **Objective 3: answer "can u reach v and v reach u?"** by checking they share a component.

| # | Problem | Objective |
|---|---|---|
| 1 | Critical Connections in a Network (1192) | 1 (bridges, related idea) |
| 2 | Longest Cycle in a Graph (2360) | 1 |
| 3 | Number of Strongly Connected Components (drill) | 1 |
| 4 | Minimum Number of Edges to Reverse for Reachability (drill) | 2 |

## Idea
Two DFS passes. The first records nodes in the order they finish. The second walks the reversed graph in reverse finish order. Each DFS tree in the second pass is exactly one strongly connected component.

## Real-life usage
- Web crawling and link analysis: groups of pages that all link to each other.
- Deadlock detection: a cycle of waiting processes is a strongly connected group in the wait-for graph.
- Compiler and static analysis: circular dependencies between modules are components to refactor together.
- Social networks: tight clusters where every member can reach every other through follows.

## Why it works
The node with the latest finish time in the first pass belongs to a source component of the condensed DAG. Reversing edges turns that source into a sink, so the second DFS from it stays inside its component and cannot leak into others. Repeating this in decreasing finish order peels components off one at a time.

## Limits
- Recursion depth equals the longest DFS path. Large chains need an explicit stack.
- Works on directed graphs only. For undirected graphs, bridges and articulation points are the analogous tools.
- The output is a partition. It does not give paths between nodes inside a component.

## Complexity
| Item | Cost |
|---|---|
| Time | O(n + m) |
| Space | O(n + m) for the reversed graph |

## Implementation
```java
import java.util.*;

final class Kosaraju {
    // Returns comp[u] = component id for each node. Ids are 0..count-1.
    static int[] scc(int n, List<List<Integer>> adj) {
        List<List<Integer>> rev = new ArrayList<>();
        for (int i = 0; i < n; i++) rev.add(new ArrayList<>());
        for (int u = 0; u < n; u++)
            for (int v : adj.get(u)) rev.get(v).add(u);

        boolean[] seen = new boolean[n];
        int[] finish = new int[n];
        int fpos = 0;
        for (int s = 0; s < n; s++)
            if (!seen[s]) fpos = dfsFinish(s, adj, seen, finish, fpos);

        int[] comp = new int[n];
        Arrays.fill(comp, -1);
        int count = 0;
        for (int i = n - 1; i >= 0; i--) {
            int s = finish[i];
            if (comp[s] == -1) {
                assign(s, rev, comp, count);
                count++;
            }
        }
        return comp;
    }

    // iterative DFS that records finish order; avoids deep recursion
    private static int dfsFinish(int s, List<List<Integer>> adj, boolean[] seen, int[] finish, int fpos) {
        Deque<int[]> stack = new ArrayDeque<>();   // {node, next child index}
        seen[s] = true;
        stack.push(new int[]{s, 0});
        while (!stack.isEmpty()) {
            int[] top = stack.peek();
            int u = top[0];
            if (top[1] < adj.get(u).size()) {
                int v = adj.get(u).get(top[1]++);
                if (!seen[v]) {
                    seen[v] = true;
                    stack.push(new int[]{v, 0});
                }
            } else {
                stack.pop();
                finish[fpos++] = u;
            }
        }
        return fpos;
    }

    // plain DFS on the reversed graph labels one component
    private static void assign(int s, List<List<Integer>> rev, int[] comp, int id) {
        Deque<Integer> stack = new ArrayDeque<>();
        stack.push(s);
        comp[s] = id;
        while (!stack.isEmpty()) {
            int u = stack.pop();
            for (int v : rev.get(u)) {
                if (comp[v] == -1) {
                    comp[v] = id;
                    stack.push(v);
                }
            }
        }
    }
}
```

## Variants
| Variant | Change | When to use |
|---|---|---|
| Tarjan's algorithm | one DFS with low-link values | one pass, no reversed graph |
| Condensed DAG | add an edge between components for each cross edge | run topological logic on components |
| Source and sink counts | count components with no incoming or outgoing component edges | minimum edges to make the graph strongly connected |
| Undirected bridges | low-link on an undirected DFS | critical connections |

## Pitfalls
- Running the second pass on the original graph instead of the reversed one.
- Iterating finish order forwards instead of backwards.
- Expecting the component ids to follow any particular order. They do not.

## Recall
<details><summary>Answer</summary>

Why does the second pass use the reversed graph? Starting from the node that finishes last, a DFS on the original graph could leak into other components. Reversing the edges makes that node's component a sink, so the DFS stays inside it.
</details>
