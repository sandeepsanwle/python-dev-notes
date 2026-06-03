# 10 — API Calls

> Communicating with web services over HTTP.

> **Learning path:** Topic **10 of 15** · **Previous:** [09 — Logging](./09-logging.md) · **Next:** [11 — Serialization](./11-serialization.md)

## Difficulty Level

- **Intermediate**

## 1. Basic Definition

**API calls** are HTTP requests made to web services to send or retrieve data, commonly performed in Python using the `requests` library (sync) or `httpx`/`aiohttp` (async).

## 2. Simple Explanation

An API call is like **ordering at a restaurant counter**: you send a request ("give me this data"), and the server responds. Python handles the conversation over the internet.

## 3. Why It Is Used

- To integrate with third-party services (payments, maps, AI).
- To consume and provide data between systems.
- To build clients for REST/GraphQL APIs.

## 4. Key Points

- HTTP methods: GET (read), POST (create), PUT/PATCH (update), DELETE.
- Status codes: 2xx success, 4xx client error, 5xx server error.
- Send JSON with `json=`; read with `response.json()`.
- Always set timeouts and handle errors.
- Use headers for auth tokens and content types.

## 5. Syntax

```python
import requests
resp = requests.get(url, params={}, headers={}, timeout=10)
resp.raise_for_status()
data = resp.json()
```

## 6. Example

```python
import requests

resp = requests.get(
    "https://api.github.com/users/torvalds",
    timeout=10,
)
resp.raise_for_status()
data = resp.json()
print(data["public_repos"])

# POST with JSON
payload = {"title": "Hello", "body": "World"}
r = requests.post("https://httpbin.org/post", json=payload, timeout=10)
print(r.status_code)         # 200
```

## 7. Real World Use Case

- Calling a payment gateway to charge a card.
- Fetching weather/stock/AI model responses.
- Microservices communicating internally.

## 8. Interview Questions

1. **Q:** GET vs POST? **A:** GET retrieves data (idempotent); POST sends data to create resources.
2. **Q:** What does `raise_for_status` do? **A:** Raises an exception for 4xx/5xx responses.
3. **Q:** Why set a timeout? **A:** To avoid hanging forever on a slow/unresponsive server.
4. **Q:** How to send JSON? **A:** Use `json=payload`; it sets the body and content-type.
5. **Q:** How to authenticate? **A:** Via headers (`Authorization: Bearer <token>`) or auth params.

## 9. Common Mistakes

- Not setting timeouts (hangs).
- Ignoring status codes/errors.
- Hardcoding secrets in code instead of env vars.
- Not reusing a `Session` for many requests (performance).

## 10. Advanced Notes

- `requests.Session` reuses connections (connection pooling).
- Retries/backoff via `urllib3` `Retry` adapters.
- Async high-concurrency: `httpx.AsyncClient` / `aiohttp`.
- Rate limiting, pagination, and caching are common production concerns.

---

**Topic 10 of 15** in [Python Intermediate](./README.md) · Follow topics in order.

[← 09 — Logging](./09-logging.md) · [📚 All topics](./README.md) · [11 — Serialization →](./11-serialization.md)

[⬅️ Back to Python Intermediate](./README.md)
