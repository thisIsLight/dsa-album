# 03 Storage
Status: `new`

## Objectives
- **Store large files outside the database**, and keep a URL in the row.
- **Choose durability and replication** for file storage.
- **Index content for search** with an inverted index.

```
Storage
├── Obj 1: large files  → object store, URL in the database
├── Obj 2: durability   → replicas across zones, or erasure coding
└── Obj 3: search       → inverted index, fed from the primary
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Design Dropbox or Google Drive (file upload) | 1 |
| 2 | Design a backup service (durability) | 2 |
| 3 | Design a search engine (text lookup) | 3 |

## Triggers
- Images, video, backups → object storage, not the database.
- Full-text or fuzzy search → search index, updated from the primary through change events.
- Shared file system semantics → distributed file system (rare in interviews).

## Visual
```
upload ─► app ─► object store (chunked)     key: videos/123.mp4
           └──► database row: video_id, object key, size, status

inverted index: term "kafka" → [doc 4, doc 19, doc 88]
```

## Design template
```
Upload: multipart, resumable chunks → object store
Metadata: database row with object key and status
Durability: copies across zones, or erasure coding
Search: index fed from database change events; a few seconds behind
```

## Complexity
| Operation | Cost |
|---|---|
| Object put or get | one request; transfer time grows with size |
| Inverted index lookup | O(number of postings for the term) |

## Pitfalls
- Storing video in the database, which bloats it and slows backups.
- Treating the search index as the source of truth. It lags behind the database.
- Skipping resumable upload for large files.

## Recall
Why keep only a URL in the database for an uploaded video?

<details><summary>Answer</summary>

The database stays small and fast, while the object store holds the large binary file with its own durability. The row points to the object.
</details>

## Sources
Hello Interview core concepts (storage, blob store); AlgoMaster 30 concepts (blob storage); Grokking building blocks (blob store, distributed search).
