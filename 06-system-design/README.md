# 🏛️ System Design (Python-Focused)

> Designing scalable, reliable systems — essential for senior interviews.

## Difficulty Level

- **Advanced**

## 📚 Contents

- [Fundamentals](#-fundamentals)
- [Scalability](#-scalability)
- [Core Building Blocks](#-core-building-blocks)
- [Python-Specific Considerations](#-python-specific-considerations)
- [A Sample Design: URL Shortener](#-sample-design-url-shortener)
- [Interview Approach](#-interview-approach)

---

## 🧱 Fundamentals

| Concept | Description |
| --- | --- |
| Latency vs Throughput | Speed of one request vs requests per second. |
| Availability | Uptime; measured in "nines" (99.9%). |
| Consistency | All nodes see the same data. |
| CAP Theorem | Pick 2 of Consistency, Availability, Partition tolerance. |
| Scalability | Vertical (bigger machine) vs horizontal (more machines). |

## 📈 Scalability

```mermaid
flowchart TD
    C[Clients] --> LB[Load Balancer]
    LB --> A1[App Server 1]
    LB --> A2[App Server 2]
    LB --> A3[App Server 3]
    A1 --> Cache[(Redis Cache)]
    A2 --> Cache
    A3 --> Cache
    A1 --> DB[(Primary DB)]
    DB --> R1[(Read Replica)]
    DB --> R2[(Read Replica)]
```

- **Horizontal scaling**: add stateless app servers behind a load balancer.
- **Caching**: Redis/Memcached to reduce DB load.
- **Database**: read replicas, sharding, indexing.
- **Async/queues**: Celery + Redis/RabbitMQ for background work.

## 🧩 Core Building Blocks

| Block | Purpose | Python Tools |
| --- | --- | --- |
| Load Balancer | Distribute traffic | Nginx, cloud LB |
| Web/App Server | Handle requests | Gunicorn/Uvicorn + Django/FastAPI |
| Cache | Fast reads | Redis, Memcached |
| Database | Persistence | PostgreSQL, MongoDB |
| Message Queue | Async tasks | Celery, RabbitMQ, Kafka |
| CDN | Static assets | CloudFront, Cloudflare |
| Search | Full-text | Elasticsearch |

## 🐍 Python-Specific Considerations

- Use **ASGI** (Uvicorn/Gunicorn) for async frameworks; **WSGI** for sync.
- The **GIL** limits CPU parallelism → scale with processes/workers.
- Offload heavy/CPU work to Celery workers or services.
- Connection pooling for databases.
- Stateless app servers enable horizontal scaling.

## 🔗 Sample Design: URL Shortener

**Requirements:** shorten a long URL → short code; redirect; track clicks.

```mermaid
flowchart LR
    U[User] --> API[FastAPI Service]
    API --> Cache[(Redis: code -> url)]
    API --> DB[(PostgreSQL)]
    API -->|cache miss| DB
```

- **Encode**: base62 of an auto-increment ID or a hash.
- **Store**: `code -> long_url` in DB; cache hot codes in Redis.
- **Redirect**: 301/302 to the long URL; increment click counter async.
- **Scale**: stateless API behind a load balancer, cache reads, replicate DB.

## 🎤 Interview Approach

1. **Clarify** requirements & constraints (scale, read/write ratio).
2. **Estimate** capacity (QPS, storage).
3. **Define** the API.
4. **Design** the high-level architecture.
5. **Deep-dive** into a component (DB schema, caching).
6. **Address** bottlenecks, scaling, failure handling.

See also: [system-design-basics.md](../07-interview-preparation/system-design-basics.md)

---

[⬅️ Back to main README](../README.md)
