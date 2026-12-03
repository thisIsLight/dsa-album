# 02 Media and large files
Status: `new`

## Objectives
- **Upload large files reliably** with chunked, resumable uploads.
- **Transcode asynchronously** into several formats and quality levels.
- **Stream adaptively** so playback adjusts to the viewer's bandwidth.

```
Media and large files
├── Obj 1: upload       → chunks, pre-signed URLs, resume
├── Obj 2: processing   → queue, transcoding workers, status
└── Obj 3: playback     → adaptive bitrate segments through a CDN
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Design YouTube (upload and playback) | 1, 2, 3 |
| 2 | Design Netflix-style video streaming | 2, 3 |
| 3 | Design a photo sharing app (large images) | 1 |

## Triggers
- Video or any big file upload → chunked and resumable, sent straight to object storage with pre-signed URLs.
- Processing after upload → queue plus transcoding workers.
- Smooth playback across networks → adaptive bitrate streaming (HLS or DASH).
- Global delivery → CDN.

## Visual
```
upload:    client ─chunks─► object store (pre-signed URL per chunk)
           └─ complete ─► queue ─► transcoders: 240p, 480p, 720p, 1080p
playback:  manifest ─► CDN ─► player switches quality per segment
```

## Design template
```
Upload: 5 MB chunks, one pre-signed URL per chunk, resume from the last good chunk
Processing: queue → one job per rendition → manifest written
Status: uploading → processing → ready (shown to the user)
Serve: CDN, adaptive segments of about 4–10 s
```

## Complexity
| Item | Cost |
|---|---|
| Chunked upload | one request per chunk; retries cost one chunk |
| Transcoding | CPU-bound; scales with worker count |

## Pitfalls
- Routing video bytes through application servers.
- Playing the file before processing finishes. Show a processing state.
- Serving one bitrate only. Playback stalls on slow networks.

## Recall
Why upload media in chunks?

<details><summary>Answer</summary>

A dropped connection only re-sends the failed chunk, and chunks can upload in parallel.
</details>

## Sources
Grokking building blocks (blob store) and case study (YouTube); Handbook (video upload and encoding); Fight Club (video upload and hosting).
