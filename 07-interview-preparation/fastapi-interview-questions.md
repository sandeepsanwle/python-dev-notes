# ⚡ FastAPI Interview Questions

> Common FastAPI interview questions with concise answers.

## 🟢 Fundamentals

1. **What is FastAPI?**
   A modern, high-performance Python web framework for building APIs using type hints, with automatic validation (Pydantic) and interactive docs (OpenAPI/Swagger).

2. **Why is FastAPI fast?**
   Built on Starlette (ASGI) and Pydantic; async support and efficient validation make it one of the fastest Python frameworks.

3. **WSGI vs ASGI?**
   WSGI is the synchronous standard (Flask/Django classic); ASGI supports async and WebSockets. FastAPI is ASGI-based (run with Uvicorn).

4. **How does FastAPI use type hints?**
   To validate/parse request data, serialize responses, and auto-generate OpenAPI docs.

5. **What is Pydantic's role?**
   Defines request/response models; validates and coerces data, raising clear errors on invalid input.

## 🟡 Intermediate

6. **Sync vs async endpoints — when to use each?**
   Use `async def` with async libraries for I/O-bound concurrency; use `def` for blocking/CPU code (FastAPI runs it in a threadpool).

7. **What is the dependency injection system?**
   `Depends()` injects reusable components (DB sessions, auth, settings), supports sub-dependencies and caching.

8. **How do you handle authentication?**
   OAuth2 password flow + JWT bearer tokens; protect routes with dependencies; hash passwords with passlib.

9. **How do path, query, and body parameters work?**
   Path params from the URL (`/items/{id}`), query params from `?key=val`, and body from Pydantic models in the request body.

10. **How does FastAPI generate docs?**
    Automatically from type hints and Pydantic models — Swagger UI at `/docs`, ReDoc at `/redoc`.

## 🔴 Advanced

11. **How do you avoid blocking the event loop?**
    Use async-compatible libraries; offload blocking work via `run_in_executor`/`asyncio.to_thread`; never call blocking I/O in `async def`.

12. **How do you add middleware?**
    Via `@app.middleware("http")` or ASGI middleware classes for cross-cutting concerns (CORS, timing, logging).

13. **What are background tasks?**
    `BackgroundTasks` runs work after returning the response (e.g., sending an email) without blocking the client.

14. **How do you deploy FastAPI in production?**
    Uvicorn workers under Gunicorn (or `uvicorn --workers`), behind Nginx, containerized; configure CORS, logging, and health checks.

15. **How do you test FastAPI apps?**
    With `TestClient` (Starlette) or `httpx.AsyncClient` + pytest, overriding dependencies for isolation.

## ✅ Best Practices

- Separate request/response Pydantic schemas.
- Inject DB sessions/auth via dependencies.
- Keep endpoints thin; push logic into services.
- Use async only with async libraries.
- Add health checks and structured logging.

---

[⬅️ Back to Interview Prep](./README.md)
