# 4. Pattern Recognition: Signal → Technique
Status: `new`

Read this page first when you see a new problem. Match the signal, then open the linked page.

| Problem signal | Technique | Page |
|---|---|---|
| Sorted array, find pair or triplet with a sum | Two pointers | [01](../3-algorithms/01-two-pointers.md) |
| Longest or shortest contiguous subarray or substring with a condition | Sliding window | [02](../3-algorithms/02-sliding-window.md) |
| Number of subarrays with at most / at least / exactly K distinct | Sliding window counting; exactly = AtMost(K) − AtMost(K−1) | [02](../3-algorithms/02-sliding-window.md) |
| Many range-sum queries on a static array | Prefix sum | [03](../3-algorithms/03-prefix-sum.md) |
| Count subarrays with sum k (negatives allowed) | Prefix sum + HashMap | [03](../3-algorithms/03-prefix-sum.md) |
| Sorted data, find first/last position or lower/upper bound | Binary search | [04](../3-algorithms/04-binary-search.md) |
| "Minimum X such that condition holds" (monotonic) | Binary search on answer | [04](../3-algorithms/04-binary-search.md) |
| Kth largest or smallest, median, without full sort | Quickselect or heap of size K | [08](../3-algorithms/08-quickselect.md), [22](../3-algorithms/22-heap-patterns.md) |
| Top K frequent or top K values in a stream | Heap of size K | [22](../3-algorithms/22-heap-patterns.md) |
| Merge K sorted lists | Min-heap of heads | [22](../3-algorithms/22-heap-patterns.md) |
| Running median | Two heaps | [22](../3-algorithms/22-heap-patterns.md) |
| Maximum non-overlapping intervals or activities | Greedy, sort by end | [09](../3-algorithms/09-greedy.md) |
| Merge overlapping intervals | Sort by start, sweep | [23](../3-algorithms/23-intervals.md) |
| Max concurrent events, meeting rooms | Sweep with sorted starts and ends | [23](../3-algorithms/23-intervals.md) |
| Next greater or smaller element | Monotonic stack | [18](../2-data-structures/18-monotonic-stack-queue.md) |
| Max or min of every sliding window | Monotonic deque | [18](../2-data-structures/18-monotonic-stack-queue.md), [10](../1-java-toolkit/10-deque.md) |
| Matching brackets, nesting | Stack | [12](../1-java-toolkit/12-stack.md) |
| All permutations, combinations, subsets, placements | Backtracking | [11](../3-algorithms/11-backtracking.md) |
| Problem repeats on smaller input | Recursion (+ memo) | [10](../3-algorithms/10-recursion.md) |
| Count ways, min cost, max value over steps | DP 1D | [18](../3-algorithms/18-dp-1d.md) |
| Grid paths, two strings, two indices | DP 2D | [19](../3-algorithms/19-dp-2d.md) |
| Choose items with weight limit | Knapsack | [20](../3-algorithms/20-knapsack.md) |
| Subsequence, LCS, edit distance, LIS | DP subsequence / LIS in n log n | [21](../3-algorithms/21-dp-subsequences-lis.md) |
| Tree: visit all nodes, level by level | DFS or BFS | [12](../3-algorithms/12-tree-traversals.md) |
| BST: sorted order, nearest key | Inorder, TreeMap floor/ceiling | [09](../2-data-structures/09-bst.md), [07](../1-java-toolkit/07-treemap.md) |
| Shortest path, unweighted | BFS | [13](../3-algorithms/13-dfs-bfs.md) |
| Shortest path, weights ≥ 0 | Dijkstra | [15](../3-algorithms/15-dijkstra.md) |
| Shortest path, negative edges | Bellman-Ford | [16](../3-algorithms/16-bellman-ford-0-1-bfs.md) |
| Shortest path, weights are 0 or 1 | 0-1 BFS | [16](../3-algorithms/16-bellman-ford-0-1-bfs.md) |
| Dependencies, build order, course schedule | Topological sort | [14](../3-algorithms/14-topological-sort.md) |
| Connected components, "same group?" repeatedly | Union-Find | [15](../2-data-structures/15-union-find.md) |
| Minimum cost to connect all nodes | MST (Kruskal, Prim) | [17](../3-algorithms/17-mst-kruskal-prim.md) |
| Islands, flood fill, rotting spread | Grid DFS / multi-source BFS | [27](../3-algorithms/27-grid-traversal.md) |
| Single number among pairs, subsets of n ≤ 20 | Bit manipulation, bitmask | [24](../3-algorithms/24-bit-manipulation.md) |
| Primes up to n, GCD, answer mod 10⁹+7, large power | Sieve, Euclid, modular power | [25](../3-algorithms/25-math-number-theory.md) |
| Find pattern in text in linear time | KMP | [26](../3-algorithms/26-string-algorithms.md) |
| Many substring equality checks | Rolling hash | [26](../3-algorithms/26-string-algorithms.md) |
| Prefix search, autocomplete | Trie | [11](../2-data-structures/11-trie.md) |
| Range sum or range min with point updates | Fenwick or segment tree | [16](../2-data-structures/16-segment-fenwick.md) |
| LRU or LFU cache | HashMap + doubly linked list | [17](../2-data-structures/17-lru-composite.md), [LRU](../6-lld-patterns/01-lru-cache.md) |
| Two-direction walk on sorted data with pairs | Two pointers | [01](../3-algorithms/01-two-pointers.md) |

## Quick rules
- Sorted input → think binary search or two pointers.
- "Minimum/maximum such that…" → think binary search on answer or DP.
- Unweighted shortest path → BFS. Weighted → Dijkstra (or Bellman-Ford with negatives).
- Overlapping or contiguous → think sliding window, prefix sum, or intervals.
- Choices with undo → backtracking. Choices without undo and a provable greedy → greedy.

## Recall
<details><summary>Answer</summary>

A problem asks for the shortest path where some edges have weight 0 and others weight 1. Which technique? 0-1 BFS with a deque.
</details>
