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

## Deep dive
<details><summary>In-depth explanation</summary>

Media systems have three hard parts: getting large files in reliably, turning each file into many playable versions, and delivering the right version to each viewer's connection. The same pattern covers video platforms, photo sharing and podcast hosting.

### Upload
A raw video can be gigabytes. Send it in chunks:
- Split the file into parts of about 5 MB.
- Ask the server for a pre-signed URL per part, and upload each part straight to object storage.
- Store the list of completed parts. If the connection drops, resume from the first missing part, not from the start.
- When all parts are present, the client sends a complete request. The server then starts processing.

Protocols such as tus formalize resumable uploads. Object storage multipart upload gives the parts and the final assembly. The application server only handles small control requests.

### Processing: the transcoding pipeline
An uploaded file is rarely playable as it is. Processing:
1. **Validate.** Check the file type and size, and scan for malware.
2. **Probe.** Read the duration, codecs, resolution and audio tracks.
3. **Transcode.** Encode each rendition: for example 240p, 480p, 720p and 1080p, each at a target bitrate. A bitrate ladder maps resolution to bitrate, such as 1080p at about 5 Mbps. Renditions are independent jobs, so they run in parallel on a queue of workers.
4. **Package.** Cut each rendition into segments of about 4 to 10 seconds, and write a manifest listing them.
5. **Thumbnails and metadata.** Generate preview images, and write the record's status to `ready`.

Codecs trade quality against file size and CPU: H.264 is the most compatible, H.265 and AV1 compress better but cost more to encode and decode. Processing is CPU-bound, so its cost scales with the number of worker machines and the number of renditions.

### Adaptive bitrate streaming
HLS (Apple) and DASH (open standard) deliver video as small segments listed in a manifest, one manifest per quality level. The player measures how fast segments download, and picks the next segment from the rendition its bandwidth can sustain. If the network drops, it steps down a level, and it steps up when bandwidth recovers. This is why a video starts quickly and adjusts without buffering to a stop.

Each segment is immutable, so it is cached at the CDN for a long time. The manifest changes less often, but it is short and is refreshed for live video.

### Live versus on-demand
On-demand video is processed once, then served from the CDN. Live video must be encoded and packaged continuously, with segments of a few seconds, so latency is the trade-off: short segments mean lower latency and more overhead. Live designs also need a fallback when an encoder fails.

### Storage
The original file is kept for re-encoding, but usually moved to a cheaper tier once the renditions exist. The renditions and segments live in object storage behind the CDN. The database holds metadata, status, and the URLs or keys.

### Access control
Private media uses signed URLs or signed cookies with an expiry, and DRM for premium content. The player requests a license from a license server, which the segments do not expose directly.

### How to say it
"Clients upload chunks straight to object storage with pre-signed URLs. Completing the upload enqueues transcoding jobs, one per rendition, into HLS segments with a manifest. The CDN serves the segments, and the player picks the rendition its bandwidth can sustain."

### Common mistakes
- Routing video bytes through application servers.
- Playing before processing completes, instead of showing a processing state.
- One rendition only, which stalls on slow networks.
</details>
