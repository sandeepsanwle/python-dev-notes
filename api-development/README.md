# 🔌 API Development

> Design and build robust backend APIs.

## 🎯 Overview

API development is the backbone of modern software — building the services that power web/mobile apps and integrations. This path focuses on REST principles, design, security, and best practices across frameworks.

## 🗺️ Roadmap

```mermaid
flowchart TD
    A[Python + HTTP] --> B[REST Principles]
    B --> C[Build with FastAPI/Flask/DRF]
    C --> D[Validation & Serialization]
    D --> E[Auth - JWT/OAuth2]
    E --> F[Pagination, Filtering, Versioning]
    F --> G[Docs - OpenAPI]
    G --> H[Testing & Deployment]
```

## 🪜 Beginner → Advanced Guide

| Level | Focus |
| --- | --- |
| Beginner | HTTP methods, status codes, REST basics, CRUD |
| Intermediate | Auth, validation, error handling, pagination |
| Advanced | Versioning, rate limiting, caching, docs, deployment |

## 🧠 Required Skills

- HTTP, REST, JSON
- A framework (FastAPI/Flask/DRF)
- Databases & ORMs
- Auth (JWT/OAuth2)
- API testing & documentation

## 📚 Topic Notes

### REST Principles
Resources identified by URLs, manipulated via HTTP verbs (GET/POST/PUT/PATCH/DELETE), stateless, with meaningful status codes.

| Method | Action | Idempotent |
| --- | --- | --- |
| GET | Read | Yes |
| POST | Create | No |
| PUT | Replace | Yes |
| PATCH | Partial update | No |
| DELETE | Remove | Yes |

### Validation & Serialization
Validate incoming data and serialize responses with Pydantic (FastAPI), serializers (DRF), or marshmallow (Flask).

### Authentication & Authorization
JWT bearer tokens or OAuth2; protect endpoints; distinguish authentication (who) vs authorization (what they can do).

### Pagination, Filtering, Versioning
Paginate large lists (limit/offset, cursor); allow filtering/sorting; version APIs (`/v1/`) to evolve safely.

### Error Handling
Return consistent error shapes with appropriate status codes (400/401/403/404/422/500) and helpful messages.

### Documentation (OpenAPI)
Auto-generate interactive docs (Swagger/Redoc). FastAPI does this automatically from type hints.

### Rate Limiting & Caching
Protect APIs with rate limits; cache responses (Redis, HTTP caching) to improve performance.

## 🛠️ Recommended Projects

- CRUD API with auth + DB
- Paginated, filterable resource API
- API gateway / aggregator
- Rate-limited public API

## 🎤 Interview Topics

- REST constraints & idempotency
- Status codes & error design
- Auth (JWT/OAuth2) flows
- Versioning, pagination, rate limiting
- Idempotency, caching, and security (OWASP API Top 10)

➡️ See [fastapi-interview-questions.md](../07-interview-preparation/fastapi-interview-questions.md)

## 📦 Best Libraries

`fastapi`, `flask`, `djangorestframework`, `pydantic`, `sqlalchemy`, `uvicorn`, `pytest`, `httpx`.

## ✅ Best Practices

- Use proper status codes & consistent response shapes.
- Validate all input; never trust the client.
- Version your API; document with OpenAPI.
- Secure with auth, rate limiting, and HTTPS.
- Write tests for every endpoint.

---

[⬅️ Back to main README](../README.md)
