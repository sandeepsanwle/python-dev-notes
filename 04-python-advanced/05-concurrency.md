# 05 — Concurrency

> Managing many tasks that make progress over time.

> **Learning path:** Topic **5 of 13** · **Previous:** [04 — GIL](./04-gil.md) · **Next:** [06 — Parallelism](./06-parallelism.md)

## Difficulty Level

- **Advanced**

## 1. Basic Definition

**Concurrency** is the composition of independently executing tasks that make progress over overlapping time periods. It is about *dealing with* many things at once, not necessarily executing them simultaneously.

## 2. Simple Explanation

Concurrency is **one person cooking multiple dishes**, switching between them as each needs attention. They're not all cooking at the exact same instant, but all progress together.

## 3. Why It Is Used

- To improve responsiveness and throughput for I/O-bound tasks.
- To structure programs that handle many simultaneous events.
- To overlap waiting time productively.

## 4. Key Points

- Concurrency ≠ parallelism (concurrency is structure; parallelism is simultaneous execution).
- Python concurrency tools: `threading`, `asyncio`, `concurrent.futures`.
- I/O-bound → threads or asyncio; CPU-bound → multiprocessing (parallelism).
- Requires synchronization to avoid races on shared state.
- Cooperative (asyncio) vs preemptive (threads) scheduling.

## 5. Syntax

```python
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor() as ex:
    futures = [ex.submit(task, x) for x in items]
```

## 6. Example

```python
import concurrent.futures, urllib.request

urls = ["https://example.com"] * 5

def fetch(url):
    with urllib.request.urlopen(url) as r:
        return len(r.read())

with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
    sizes = list(ex.map(fetch, urls))
print(sizes)
```

## 7. Real World Use Case

- A web server handling many simultaneous connections.
- A scraper fetching many pages concurrently.
- Event-driven systems and message consumers.

## 8. Interview Questions

1. **Q:** Concurrency vs parallelism? **A:** Concurrency is managing multiple tasks over time; parallelism is executing them simultaneously.
2. **Q:** Which model for I/O-bound? **A:** Threads or asyncio.
3. **Q:** Which for CPU-bound? **A:** Multiprocessing (true parallelism).
4. **Q:** Cooperative vs preemptive? **A:** Cooperative yields at `await`; preemptive can switch anytime.
5. **Q:** What problems arise from shared state? **A:** Race conditions, deadlocks, requiring synchronization.

## 9. Common Mistakes

- Conflating concurrency with parallelism.
- Choosing the wrong model for the workload.
- Unsynchronized shared mutable state.
- Over-threading causing context-switch overhead.

## 10. Advanced Notes

- `asyncio.TaskGroup` (3.11+) provides structured concurrency.
- Backpressure and bounded queues prevent overload.
- Combine asyncio with executors for mixed workloads.
- Actor model / message passing avoids shared-state pitfalls.

---

**Topic 05 of 13** in [Python Advanced](./README.md) · Follow topics in order.

[← 04 — GIL](./04-gil.md) · [📚 All topics](./README.md) · [06 — Parallelism →](./06-parallelism.md)

[⬅️ Back to Python Advanced](./README.md)
