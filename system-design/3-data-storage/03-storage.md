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

## Deep dive
<details><summary>In-depth explanation</summary>

Storage in a system design has three jobs: hold large files cheaply and durably, let clients upload them reliably, and let users search the text inside them. Each job has its own tool.

### Object storage
Object storage (S3-style) keeps immutable objects under flat keys, such as `videos/123/original.mp4`. It is not a file system: there are no in-place edits, and folders are only prefixes in the key. You replace an object by writing a new one.

**Durability.** Object stores copy each object across several disks and zones, or use erasure coding. Replication with three copies costs three times the storage. Erasure coding splits data into, for example, 10 data pieces and 4 parity pieces, which survives the loss of any 4 pieces and costs about 1.4 times the storage. Cloud providers quote very high durability figures for this; the interview point is that durability comes from replication across failure domains, not from one disk being reliable.

**Multipart upload.** Large objects are uploaded in parts. Each part can be retried alone, and parts upload in parallel. The client finishes with a complete request that stitches the parts together. Parts are usually at least 5 MB, except the last.

**Pre-signed URLs.** The application gives the client a time-limited URL for one object or part. The upload goes straight to storage, so large bytes never pass through application servers. The app records the object key and status in its database.

**Lifecycle.** Rules move old objects to cheaper, slower tiers, or delete them. Backups and logs often use this.

### The database row
Keep metadata in the database, and the bytes in object storage: `video_id`, `object_key`, `size`, `status`, `owner_id`. The database stays small and fast, and the row says where the bytes are. Status moves through `uploading`, `processing`, `ready`, so a reader never sees a half-written file.

### Distributed file systems
HDFS-style systems split files into large blocks (128 MB is a common default), keep a metadata server that maps files to blocks, and replicate blocks across machines. They suit batch processing of huge files. For a user-facing file upload, object storage is usually the better answer.

### Search: the inverted index
A search index maps each term to the documents that contain it:

"kafka" → [doc 4, doc 19, doc 88]

Building it:
1. Tokenize the text into terms, lowercase them, and remove stop words.
2. Stem or lemmatize, so "running" and "run" match.
3. Append document IDs to each term's postings list.

Ranking uses term frequency and rarity, usually BM25 in practice. A query for two terms intersects two postings lists.

**Sharding the index.** Shard by document (each shard indexes some documents, and a query asks all shards) or by term (each shard holds some terms, and a query goes to the shards for its terms). Document sharding is the common choice because it keeps writes simple.

**Keeping it in sync.** Feed the index from change events of the primary store (change data capture). The index lags by seconds, so it must never be the source of truth.

### How to say it
"Uploads go directly to object storage through pre-signed chunked URLs. The database row holds the object key and status. Search runs on an inverted index fed from change events, so it can be a few seconds behind."

### Common mistakes
- Storing video bytes in the database.
- Treating the search index as the primary data.
- Skipping resumable upload for large files.
</details>
