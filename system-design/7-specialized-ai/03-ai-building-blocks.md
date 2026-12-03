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

## Deep dive
<details><summary>In-depth explanation</summary>

Serving a language model is different from serving a web API. Each request is slow and costly, work is measured in tokens rather than requests, and the model needs large amounts of GPU memory. The design questions are cost per request, latency the user feels, and how to keep answers grounded in the right documents.

### Inference in two phases
A model generates text in two phases:
- **Prefill.** The prompt is processed in one pass. Work grows with prompt length. This phase is compute-heavy.
- **Decode.** Output tokens are produced one at a time. Each token reuses a **KV cache** of attention states from earlier tokens. This phase is limited by memory bandwidth, and the KV cache grows with both prompt and output length.

The metrics that match user experience:
- **Time to first token (TTFT).** How long until text starts appearing. Driven by prefill and queueing.
- **Inter-token latency.** The pause between tokens. Driven by decode speed.
- **Throughput.** Tokens per second per GPU, which sets cost.

### Batching
A GPU is wasteful with one request at a time. Batching runs several requests together:
- **Static batching** waits for a full batch. Adds delay.
- **Continuous batching** adds new requests to the running batch as earlier ones finish. Much better throughput and latency. Modern serving systems use it.

The trade-off is a small added wait to fill a batch. Set a maximum wait, such as 20 ms, so a lone request is not stuck.

### Cost and capacity
Providers bill per input and output token. A design should estimate tokens per request, requests per day, and GPUs needed. Options to lower cost: a smaller model for easy requests (routing), quantization (fewer bits per weight, less memory, some quality loss), and caching.

### Caching model responses
- **Exact-match cache.** Key = hash of model version and prompt. Works for repeated identical requests, such as a fixed FAQ. Free-form chat rarely repeats exactly.
- **Semantic cache.** Find a past prompt whose embedding is close, and reuse its answer. Higher hit rate, but a wrong match returns a wrong answer, so use a high similarity threshold and log the matches.

### Retrieval-augmented generation (RAG)
To answer from private documents without retraining the model:
1. **Chunk** the documents, for example 300 to 500 tokens each, with a small overlap so sentences at a boundary are not lost.
2. **Embed** each chunk into a vector with an embedding model. Store the vectors in a vector index.
3. **Retrieve** for a query: embed the query, find the top K nearest chunks (K around 5).
4. **Generate**: put the chunks in the prompt, with instructions to answer only from them and cite them.

**Approximate nearest neighbour search.** Exact search compares the query to every vector, which is too slow at scale. HNSW builds a layered graph where each search walks a few edges, so it runs in about O(log n) time. It trades a little recall (some true neighbours missed) for speed.

**Hybrid search.** Keyword search (BM25) and vector search each miss things the other finds. Combine them, and re-rank the merged results with a stronger model.

### Evaluation and safety
Measure before and after every change:
- **Retrieval quality.** Recall at K: does the right chunk appear in the top K?
- **Answer quality.** Groundedness: is each claim supported by the retrieved text? Human review on a sample, plus automated checks.
- **Guardrails.** Filter unsafe input and output, and refuse requests outside the product's scope.

A model upgrade can make answers better in one way and worse in another. A fixed evaluation set is how you tell.

### Fallbacks
Set a timeout on model calls. On timeout, route to a smaller model or a canned response, and bound the request queue so overload fails fast instead of piling up.

### How to say it
"Answers come from a RAG pipeline: documents are chunked and embedded into an HNSW index, the top five chunks go into the prompt, and the model must cite them. Serving uses continuous batching on a GPU pool, with a 20 ms batching window. Exact-match caching handles repeated FAQs, and a fixed evaluation set guards quality."

### Common mistakes
- Assuming cache hits on free-form prompts.
- Sending too much context, which raises cost and latency.
- No evaluation set, so no way to know a change helped.
</details>
