# 02 CDN and edge
Status: `new`

## Objectives
- **Serve static content near the user** to cut latency.
- **Take load off the origin** servers.
- **Control staleness** with TTLs and versioned file names.

```
CDN and edge
├── Obj 1: latency      → edge servers near users
├── Obj 2: origin load  → edge hit rate, origin shield
└── Obj 3: freshness    → versioned names, TTL, purge
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Design a video streaming service (video segments) | 1 |
| 2 | Design a photo sharing app (image delivery) | 2 |
| 3 | Design a web app with frequent frontend releases | 3 |

## Triggers
- Users spread across regions, serving images, scripts or video segments → CDN.
- Content updates → change the file name, instead of waiting for a TTL or purging.
- Personalized responses → do not cache at the edge, or cache per user with care.

## Visual
```
user (Tokyo) ─► edge (Tokyo) ─hit─► file
                   │ miss
                   ▼
             origin (us-east) ─► file ─► edge stores it with TTL
```

## Design template
```
Static assets: /static/app.3f9c.js, Cache-Control: max-age=31536000 (versioned name)
Images and video: pull from origin, TTL 1 day
Updates: new version name, not purge
Origin shield: one regional cache fetches from the origin
```

## Complexity
| Item | Cost |
|---|---|
| Edge hit | short round trip to a nearby server |
| Edge miss | one trip to the origin |

## Pitfalls
- Reusing the same file name after an update. Users keep the old file until the TTL expires.
- Caching private data at the edge.
- Sending all video to the origin. The CDN removes most origin reads.

## Recall
How do you ship a frontend fix without waiting for the CDN TTL?

<details><summary>Answer</summary>

Give the file a new versioned name. The old file stays cached harmlessly, and the new name is fetched on its first request.
</details>

## Deep dive
<details><summary>In-depth explanation</summary>

A CDN is a network of cache servers, called edge servers or points of presence, placed close to users. Each edge holds copies of content it has served recently. The CDN reduces latency for the user and load on the origin, which is the server that holds the original content.

### Routing a user to an edge
The user's DNS lookup or anycast routing sends them to a nearby edge. Anycast means the same IP address is announced from many locations, and the network delivers each packet to the closest one. The edge either serves the content from its cache (a hit) or fetches it from the origin and stores it (a miss).

### Push versus pull
- **Pull.** The edge fetches content from the origin the first time someone asks, then caches it. Simple, and the common default for websites and media. The first request to each edge is slow.
- **Push.** The origin uploads content to the CDN ahead of time. Good for known, large, rarely changing files, such as a game update, but it uses storage on every edge that receives it.

### Cache keys and headers
The edge builds a cache key from the URL, and sometimes parts of headers. The origin controls caching with headers:
- `Cache-Control: max-age=3600` means fresh for an hour, at both browser and edge.
- `s-maxage` sets a separate lifetime for shared caches such as the CDN.
- `stale-while-revalidate` lets the edge serve a stale copy while it fetches a new one.
- `ETag` and `Last-Modified` let the edge send a cheap conditional request, which gets a `304 Not Modified` if the content is unchanged.

Vary headers, such as `Vary: Accept-Encoding`, split one URL into several cached copies. Too many splits lower the hit rate.

### Freshness: versioning versus purge
Purge (invalidate) removes an object from every edge. It is slow and not guaranteed to be instant everywhere. The reliable approach for static assets is **versioned names**: the build writes `app.3f9c.js`, and the HTML references that name. A new release gets a new name, so no purge is needed, and the old file can stay cached for a year with `max-age=31536000`.

### Origin shield
Without a shield, every edge in every region can miss at the same time and send requests to the origin. An origin shield is one extra cache layer that sits between the edges and the origin. Misses from all edges funnel through it, so the origin sees far fewer requests.

### Video
Video is delivered as many small segments, usually a few seconds each, listed in a manifest. Each segment is immutable, so it can be cached for a long time. The manifest changes more often, so it gets a short TTL. This is why streaming works well on a CDN.

### Private content
Private files need signed URLs or signed cookies, with an expiry time and a signature the edge checks. Never cache personalized responses at a shared edge without a key that includes the user.

### How to say it
"Static assets and video segments go through a CDN with versioned names and long TTLs. The origin sits behind a shield, so a regional miss does not reach it directly. Private files use signed URLs that expire."

### Common mistakes
- Reusing a file name after an update.
- Caching private responses at a shared edge.
- Relying on purge for correctness.
</details>
