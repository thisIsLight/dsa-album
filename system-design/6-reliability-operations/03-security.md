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

## Deep dive
<details><summary>In-depth explanation</summary>

Security in a system design answers four questions: who is calling, what are they allowed to do, how is data protected while moving and at rest, and how are attacks on the system limited. Each question has a standard answer that interviewers expect you to name.

### Authentication: who is this?
**Password storage.** Hash passwords with a slow, salted algorithm: argon2id, scrypt, or bcrypt. Fast hashes such as SHA-256 let attackers test billions of guesses per second on stolen hashes. The salt stops identical passwords from producing identical hashes, and the cost factor keeps each guess expensive.

**Sessions.** After login, the server creates a session record and gives the browser an ID in a cookie. Set the cookie `HttpOnly` (scripts cannot read it), `Secure` (only over HTTPS), and `SameSite` (limits cross-site sending). The server can revoke a session instantly by deleting it.

**Tokens (JWT).** A JWT is a signed JSON document: header, payload and signature, base64-encoded. Any service with the public key can verify it without calling a session store, which suits many services. Its weakness is revocation: a valid token works until it expires. So keep access tokens short (5–15 minutes) and pair them with a refresh token, which the server stores and can revoke.

JWT pitfalls to name: always check the signature and the algorithm the server expects (never accept `none`), check `exp` (expiry) and `aud` (intended audience), and never put secrets in the payload, since it is only encoded, not encrypted.

### Delegated access: OAuth 2.0 and OpenID Connect
OAuth 2.0 lets a third-party app act on a user's behalf without the password. The authorization code flow with PKCE is the standard for web and mobile apps: the app redirects the user to log in, receives a short code, and exchanges it for tokens. OpenID Connect adds an identity token on top, which tells the app who the user is.

### Authorization: what may they do?
- **RBAC.** Users have roles, roles have permissions. Check the permission on each endpoint, not just that the user is logged in. Most authorization bugs are missing checks, not broken crypto.
- **ABAC.** Decisions use attributes: the user's department, the resource's owner, the time of day. More flexible, more complex.
- **Resource ownership.** For user data, check that the record belongs to the caller. An ID in the URL is not proof of ownership.

### Encryption
- **In transit.** TLS 1.2 or later, with 1.3 preferred. Terminate TLS at the edge or the gateway, and use TLS between internal services where data is sensitive.
- **At rest.** Encrypt storage. Use envelope encryption: each object or file gets a data key, and a master key in a key management service (KMS) encrypts those data keys. Rotating the master key does not require rewriting all data.

### Secrets
Passwords, API keys and certificates belong in a secrets manager, read at runtime, never in source code, images or plain environment files in version control. Rotate them on a schedule, and immediately after any suspected leak. Short-lived credentials, issued per job or per instance, limit the damage of a leak.

### Abuse
Protect public endpoints with rate limits per account and per IP. Login endpoints get the strictest limits, for example 5 failed attempts per minute per account, with a lockout or CAPTCHA after that. Bots and scrapers are handled with rate limits, behavior signals and CAPTCHA. Log failed logins and alert on spikes.

### How to say it
"Passwords use argon2id. Users log in with a session cookie for the web, and short-lived JWTs with revocable refresh tokens for the API. Every endpoint checks a role and ownership. Data is encrypted with keys from a KMS, and login is rate limited per account and per IP."

### Common mistakes
- Fast password hashing.
- Long-lived JWTs that cannot be revoked.
- Checking that the user is logged in, but not whether they own the resource.
</details>
