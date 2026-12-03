# 03 AI building blocks
Status: `new`

## Objectives
- **Serve models within a cost and latency target** with batching and GPU capacity.
- **Cache repeated work** where prompts or inputs repeat exactly.
- **Retrieve context with vector search** for answers that use private documents.

```
AI building blocks
├── Obj 1: serving     → GPU pool, dynamic batching, token-based cost
├── Obj 2: caching     → exact-match cache keyed by model and prompt
└── Obj 3: retrieval   → embeddings, vector index, top-k context
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Design a ChatGPT-style serving system | 1 |
| 2 | Design an LLM customer support bot | 2, 3 |
| 3 | Design an AI code assistant | 1, 3 |

## Triggers
- A model call is in the design → name a GPU pool, batching, and per-token cost.
- Identical prompts repeat → response cache keyed by model version and prompt.
- Answers must use private documents → retrieval: embed, search, take top-k, then generate.
- Quality matters → add an evaluation step and a fallback model.

## Visual
```
documents ─embed─► vector index
query ─embed─► top-k search ─► prompt + context ─► model server (GPU batch) ─► answer

cache: hash(model, prompt) ─hit─► cached answer
```

## Design template
```
Serving: GPU pool, dynamic batching (wait up to 20 ms), cost per token
Cache: exact-match key = hash(model version, prompt); TTL set per use case
Retrieval: embeddings, approximate nearest neighbour index (HNSW), top 5 chunks
Fallback: smaller model on timeout; bounded request queue
```

## Complexity
| Item | Cost |
|---|---|
| Approximate nearest neighbour search (HNSW) | about O(log n) per query |
| Batching | more throughput, a small added wait |

## Pitfalls
- Expecting cache hits on free-form prompts. They rarely repeat exactly.
- Sending too much context. Cost and latency grow with tokens.
- No evaluation. You cannot tell whether a model change made answers worse.

## Recall
Why embed both the documents and the query with the same model?

<details><summary>Answer</summary>

The same embedding model places text with similar meaning near each other, so search finds relevant passages even when the wording differs.
</details>

## Sources
Grokking building blocks (AI building blocks) and AI case studies (ChatGPT, customer support bot, code assistant); AlgoMaster System Design Fundamentals (vector databases).
