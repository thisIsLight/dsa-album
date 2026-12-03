# 03 Security
Status: `new`

## Objectives
- **Authenticate and authorize** every request.
- **Protect data in transit and at rest** with TLS and encryption.
- **Keep secrets and abuse under control** with a secrets manager and rate limits.

```
Security
├── Obj 1: identity   → password hash, session or JWT, roles
├── Obj 2: data       → TLS in transit, encryption at rest with managed keys
└── Obj 3: abuse      → secrets manager, rate limits, CAPTCHA
```

| # | Canonical use | Objective |
|---|---|---|
| 1 | Design a login service (any app with accounts) | 1 |
| 2 | Design a payment system (card data) | 2 |
| 3 | Design a public API (scraping and bots) | 3 |

## Triggers
- Users log in → session, or a short-lived JWT with a refresh token.
- Third-party apps need access → OAuth 2.0 authorization code flow.
- "Who can do what?" → RBAC roles, or a per-resource permission check.
- Keys or passwords in code → secrets manager, with rotation.
- Bots, scraping, login attempts → rate limits, plus CAPTCHA.

## Visual
```
login ─► auth service ─► JWT (15 min) + refresh token ─► client
request: Authorization: Bearer <jwt>
  gateway verifies the signature ─► service checks the role for this action
TLS at the edge; storage encrypted with keys from a KMS
```

## Design template
```
Authentication: password hashed with bcrypt or argon2; JWT 15 min; refresh token revocable
Authorization: RBAC, role → permissions, checked on every endpoint
Secrets: secrets manager, not environment files; rotate keys
Abuse: login limited to 5 attempts per minute per account and per IP
```

## Complexity
| Item | Cost |
|---|---|
| JWT verification | O(1) signature check, no store lookup |
| Session lookup | O(1) with a key-value store |

## Pitfalls
- Storing passwords with a fast hash such as plain SHA-256.
- Long-lived JWTs that cannot be revoked.
- Checking who the user is but not what they may do.

## Recall
Why use short-lived access tokens with refresh tokens?

<details><summary>Answer</summary>

A stolen access token expires quickly. Refresh tokens are stored server-side, so they can be revoked.
</details>

## Sources
AlgoMaster 30 concepts (API security, authentication); AlgoMaster System Design Fundamentals (AuthN vs AuthZ, JWT, OAuth2, RBAC, secrets management); Hello Interview core concepts (API design, auth).
