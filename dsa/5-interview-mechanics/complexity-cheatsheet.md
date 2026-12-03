# 5a. Complexity cheat sheet
Status: `new`

## Collections (Java)
| Structure | get / access | insert | remove | search | iterate order |
|---|---|---|---|---|---|
| `ArrayList` | O(1) by index | O(1) end, O(n) middle | O(n) | O(n) | insertion |
| `ArrayDeque` | — | O(1) both ends | O(1) both ends | O(n) | head → tail |
| `LinkedList` | O(n) | O(1) at known node | O(1) at known node | O(n) | insertion |
| `HashMap` | O(1) avg | O(1) avg | O(1) avg | O(1) avg | none |
| `HashSet` | — | O(1) avg | O(1) avg | O(1) avg | none |
| `TreeMap` | O(log n) | O(log n) | O(log n) | O(log n) | sorted by key |
| `TreeSet` | — | O(log n) | O(log n) | O(log n) | sorted |
| `PriorityQueue` | peek O(1) | O(log n) | poll O(log n) | O(n) | heap order |
| `LinkedHashMap` | O(1) avg | O(1) avg | O(1) avg | O(1) avg | insertion or access |

## Sorting and selection
| Algorithm | Time | Space | Stable |
|---|---|---|---|
| Merge sort | O(n log n) | O(n) | yes |
| Quick sort | O(n log n) avg, O(n²) worst | O(log n) | no |
| Heap sort | O(n log n) | O(1) | no |
| Counting sort | O(n + k) | O(k) | yes |
| Quickselect | O(n) avg, O(n²) worst | O(1) | — |
| `Arrays.sort(int[])` | O(n log n) | — | not relevant for primitives |
| `Arrays.sort(Object[])` | O(n log n) | O(n) | yes (TimSort) |

## Graph algorithms
| Algorithm | Time | Use when |
|---|---|---|
| BFS / DFS | O(V + E) | traversal, unweighted shortest path (BFS) |
| Topological sort | O(V + E) | DAG ordering |
| Dijkstra (heap) | O((V + E) log V) | weights ≥ 0 |
| Bellman-Ford | O(V·E) | negative edges |
| 0-1 BFS | O(V + E) | weights 0 or 1 |
| Kruskal | O(E log E) | MST, edge list |
| Prim (heap) | O(E log V) | MST, dense or adjacency |
| Union-Find | O(α(n)) per op | connectivity |

## Other
| Technique | Time |
|---|---|
| Binary search | O(log n) |
| Two pointers, sliding window | O(n) |
| Prefix sum query | O(1) after O(n) build |
| Fenwick / segment tree | O(log n) per op |
| KMP | O(n + m) |
| Sieve | O(n log log n) |
| Fast power | O(log exp) |
| Trie insert/search | O(L) |
| Backtracking subsets | O(n · 2ⁿ) |
| Backtracking permutations | O(n · n!) |

## Recall
<details><summary>Answer</summary>

What is the time complexity of Dijkstra with a binary heap, and what must hold for it to be correct? O((V + E) log V); all edge weights must be non-negative.
</details>
