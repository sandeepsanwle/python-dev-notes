# ⚡ FastAPI Development

> Modern, fast (high-performance) async APIs with automatic docs.

## 🎯 Overview

FastAPI is a modern, high-performance web framework for building APIs with Python type hints. It offers async support, automatic validation via Pydantic, and auto-generated interactive OpenAPI docs — making it a top choice for production APIs and ML model serving.

## 🗺️ Roadmap

```mermaid
flowchart TD
    A[Python + Type Hints + Async] --> B[FastAPI Basics]
    B --> C[Path/Query/Body Params]
    C --> D[Pydantic Models]
    D --> E[Dependency Injection]
    E --> F[Async Endpoints & DB]
    F --> G[Auth & JWT]
    G --> H[Middleware & Background Tasks]
    H --> I[Testing & Production Deploy]
```

## 🪜 Beginner → Advanced Guide

| Level | Focus |
| --- | --- |
| Beginner | Routing, parameters, Pydantic request/response models |
| Intermediate | Dependencies, async DB (SQLAlchemy/async), error handling |
| Advanced | JWT auth, middleware, background tasks, WebSockets, testing, deployment |

## 🧠 Required Skills

- Python type hints & async/await
- Pydantic models & validation
- HTTP/REST, JSON, OpenAPI
- ASGI servers (Uvicorn/Gunicorn)

## 📚 Topic Notes

### FastAPI Basics
Define an app and routes with decorators; type hints drive validation and docs (Swagger UI at `/docs`).

```python
from fastapi import FastAPI
app = FastAPI()

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}
```

### Async APIs
Use `async def` endpoints with async libraries (`httpx`, `asyncpg`, SQLAlchemy async) for high concurrency. Avoid blocking calls in async paths.

### Pydantic
Request/response bodies are Pydantic models — automatic validation, parsing, and serialization. Define schemas with types and `Field` constraints.

```python
from pydantic import BaseModel
class Item(BaseModel):
    name: str
    price: float
```

### Dependency Injection
`Depends()` injects reusable dependencies (DB sessions, auth, settings), supports sub-dependencies and caching.

### Authentication & JWT
OAuth2 password flow + JWT bearer tokens. Hash passwords (passlib), issue/verify tokens (`python-jose`), protect routes with dependencies.

### Middleware
Add cross-cutting logic (CORS, timing, logging) via `@app.middleware("http")` or ASGI middleware.

### Production APIs
Run with Uvicorn workers under Gunicorn; configure CORS, rate limiting, logging, and health checks; containerize with Docker.

## 🛠️ Recommended Projects

- CRUD REST API with JWT auth + Postgres
- ML model serving API
- Async web scraper API
- Real-time API with WebSockets

## 🎤 Interview Topics

- Sync vs async endpoints; when to use each
- Pydantic validation & serialization
- Dependency injection system
- OAuth2/JWT authentication flow
- ASGI vs WSGI; FastAPI vs Flask/Django

➡️ See [fastapi-interview-questions.md](../07-interview-preparation/fastapi-interview-questions.md)

## 📦 Best Libraries

`fastapi`, `uvicorn`, `pydantic`, `sqlalchemy`, `asyncpg`, `alembic`, `python-jose`, `passlib`, `httpx`, `pytest`.

## ✅ Best Practices

- Use Pydantic models for all I/O; separate request/response schemas.
- Inject DB sessions via dependencies.
- Keep endpoints thin; push logic into services.
- Use async only with async-compatible libraries.
- Add `/health` and structured logging for production.

---

[⬅️ Back to main README](../README.md)
