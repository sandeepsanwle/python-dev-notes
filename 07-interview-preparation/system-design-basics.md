# 🏛️ System Design Basics

> A beginner-friendly introduction to system design for interviews.

## 🎯 What Is System Design?

Designing the architecture of software systems — how components fit together to meet requirements for scale, reliability, and performance. See the deeper [system-design folder](../06-system-design/README.md).

## 🧭 The Interview Framework

```mermaid
flowchart TD
    A[1. Clarify Requirements] --> B[2. Estimate Scale]
    B --> C[3. Define API]
    C --> D[4. High-Level Design]
    D --> E[5. Data Model]
    E --> F[6. Deep Dive a Component]
    F --> G[7. Identify Bottlenecks & Scale]
```

1. **Clarify requirements** — functional & non-functional (scale, latency, availability).
2. **Estimate scale** — users, QPS, storage, read/write ratio.
3. **Define the API** — key endpoints/operations.
4. **High-level design** — boxes & arrows (clients, LB, services, DB, cache).
5. **Data model** — schema, storage choice (SQL vs NoSQL).
6. **Deep dive** — one component in detail.
7. **Scale & bottlenecks** — caching, replication, sharding, queues.

## 📚 Core Concepts

| Concept | Summary |
| --- | --- |
| **Scalability** | Vertical (bigger box) vs horizontal (more boxes). |
| **Load balancing** | Distribute requests across servers. |
| **Caching** | Store hot data in memory (Redis) to cut DB load. |
| **Database scaling** | Indexing, read replicas, sharding, partitioning. |
| **SQL vs NoSQL** | Relational/consistent vs flexible/scalable. |
| **Message queues** | Decouple & async-process (Celery, Kafka, SQS). |
| **CAP theorem** | Consistency, Availability, Partition tolerance — pick 2. |
| **CDN** | Serve static content close to users. |
| **Replication** | Copies of data for availability/reads. |
| **Statelessness** | Stateless servers scale horizontally easily. |

## 🔑 Key Numbers to Know (rough)

| Operation | Approx Latency |
| --- | --- |
| Memory reference | ~100 ns |
| Read from RAM (1MB) | ~250 µs |
| SSD random read | ~150 µs |
| Round trip in datacenter | ~500 µs |
| Read 1MB over network | ~10 ms |
| Disk seek | ~10 ms |

## 🧩 Common Design Questions

- Design a URL shortener (see [system-design](../06-system-design/README.md)).
- Design a rate limiter.
- Design a news feed.
- Design a chat application.
- Design a notification system.

## 🐍 Python-Specific Notes

- Choose ASGI (FastAPI + Uvicorn) for high-concurrency I/O.
- The GIL limits CPU parallelism → scale with worker processes.
- Offload heavy work to Celery; cache with Redis.
- Keep app servers stateless for horizontal scaling.

## ✅ Tips

- Communicate trade-offs — there's rarely one "right" answer.
- Start simple, then scale as constraints demand.
- Justify each choice with the requirements.
- Don't over-engineer for scale you don't need.

---

[⬅️ Back to Interview Prep](./README.md)
