# 14 — Asyncio

> Single-threaded concurrency with async/await.

> **Learning path:** Topic **14 of 15** · **Previous:** [13 — Multiprocessing](./13-multiprocessing.md) · **Next:** [15 — Memory Management](./15-memory-management.md)

## Difficulty Level

- **Intermediate / Advanced**

## 1. Basic Definition

**asyncio** is Python's framework for writing concurrent code using the `async`/`await` syntax and an event loop, enabling cooperative multitasking for I/O-bound operations within a single thread.

## 2. Simple Explanation

Async is **one super-efficient waiter** handling many tables: instead of standing idle while one table thinks, the waiter serves others. Tasks voluntarily "pause" at `await` points so others can run.

## 3. Why It Is Used

- To handle thousands of concurrent I/O operations efficiently.
- For high-performance network servers and clients.
- To avoid thread overhead for I/O-bound concurrency.

## 4. Key Points

- `async def` defines a coroutine; `await` yields control during I/O.
- `asyncio.run(main())` starts the event loop.
- `asyncio.gather` runs coroutines concurrently.
- Only non-blocking (`await`-able) calls yield; blocking calls stall the loop.
- Great for I/O-bound, not CPU-bound work.

## 5. Syntax

```python
import asyncio
async def main():
    await asyncio.sleep(1)
asyncio.run(main())
```

## 6. Example

```python
import asyncio

async def fetch(name, delay):
    print(f"{name} start")
    await asyncio.sleep(delay)      # non-blocking wait
    print(f"{name} done")
    return name

async def main():
    results = await asyncio.gather(
        fetch("A", 2),
        fetch("B", 1),
        fetch("C", 3),
    )
    print(results)

asyncio.run(main())   # all run concurrently (~3s, not 6s)
```

## 7. Real World Use Case

- High-throughput API servers (FastAPI, aiohttp).
- Concurrently calling many external services.
- WebSockets and real-time apps.

## 8. Interview Questions

1. **Q:** What is a coroutine? **A:** An `async def` function that can pause at `await` points.
2. **Q:** asyncio vs threading? **A:** asyncio is single-threaded cooperative concurrency; threads are preemptive.
3. **Q:** What does `await` do? **A:** Suspends the coroutine, letting the event loop run others until the awaited result is ready.
4. **Q:** How to run coroutines concurrently? **A:** `asyncio.gather()` or `asyncio.create_task()`.
5. **Q:** What breaks the event loop? **A:** Blocking calls (CPU work, `time.sleep`) — use async equivalents or executors.

## 9. Common Mistakes

- Calling a coroutine without `await` (returns a coroutine object).
- Blocking the loop with synchronous I/O or CPU work.
- Mixing blocking libraries with async code.
- Forgetting `asyncio.run` / running inside an existing loop.

## 10. Advanced Notes

- `asyncio.create_task` schedules concurrently; `gather` awaits many.
- `run_in_executor` offloads blocking work to a thread/process pool.
- Async context managers (`async with`) and iterators (`async for`).
- Structured concurrency via `asyncio.TaskGroup` (3.11+).

---

**Topic 14 of 15** in [Python Intermediate](./README.md) · Follow topics in order.

[← 13 — Multiprocessing](./13-multiprocessing.md) · [📚 All topics](./README.md) · [15 — Memory Management →](./15-memory-management.md)

[⬅️ Back to Python Intermediate](./README.md)
