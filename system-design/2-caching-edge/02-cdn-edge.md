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

## Sources
Hello Interview core concepts (CDN); AlgoMaster 30 concepts (CDN); Grokking building blocks (CDN).
