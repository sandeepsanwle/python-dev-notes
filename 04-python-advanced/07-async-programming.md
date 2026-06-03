# 07 — Async Programming

> Designing systems around async/await.

> **Learning path:** Topic **7 of 13** · **Previous:** [06 — Parallelism](./06-parallelism.md) · **Next:** [08 — Monkey Patching](./08-monkey-patching.md)

## Difficulty Level

- **Advanced**

## 1. Basic Definition

**Async programming** is a concurrency paradigm using coroutines (`async def`) and an event loop to perform non-blocking I/O, allowing a single thread to handle many operations cooperatively.

## 2. Simple Explanation

Async lets one worker **start many slow tasks and check back when each finishes**, rather than waiting idly. It's the backbone of high-performance Python web frameworks.

## 3. Why It Is Used

- To handle huge numbers of concurrent connections efficiently.
- To build fast, scalable network services.
- To avoid the memory cost of one-thread-per-connection.

## 4. Key Points

- `async def` defines coroutines; `await` suspends on awaitables.
- Event loop schedules coroutines cooperatively.
- Use async-native libraries (`httpx`, `asyncpg`, `aioredis`).
- Blocking calls stall the loop — offload them to executors.
- `gather`, `create_task`, `TaskGroup` manage concurrency.

## 5. Syntax

```python
import asyncio

async def task():
    await asyncio.sleep(1)

async def main():
    async with asyncio.TaskGroup() as tg:    # 3.11+
        tg.create_task(task())
        tg.create_task(task())

asyncio.run(main())
```

## 6. Example

```python
import asyncio

async def worker(n):
    await asyncio.sleep(n)
    return f"slept {n}s"

async def main():
    tasks = [asyncio.create_task(worker(i)) for i in (1, 2, 3)]
    for coro in asyncio.as_completed(tasks):
        print(await coro)

asyncio.run(main())
```

## 7. Real World Use Case

- FastAPI/Starlette endpoints serving thousands of requests.
- Async database drivers and message consumers.
- Real-time chat/WebSocket servers.

## 8. Interview Questions

1. **Q:** What is an awaitable? **A:** An object usable with `await` — coroutines, Tasks, Futures.
2. **Q:** Why must async code avoid blocking calls? **A:** They freeze the event loop, blocking all coroutines.
3. **Q:** `create_task` vs `await`? **A:** `create_task` schedules concurrently; awaiting directly runs sequentially.
4. **Q:** How to run blocking code in async? **A:** `loop.run_in_executor` / `asyncio.to_thread`.
5. **Q:** asyncio vs threads for 10k connections? **A:** asyncio scales better with far less memory.

## 9. Common Mistakes

- Calling blocking I/O inside coroutines.
- Forgetting to `await` coroutines.
- Mixing sync and async libraries carelessly.
- Creating tasks without awaiting/cancelling them.

## 10. Advanced Notes

- Structured concurrency via `TaskGroup` simplifies cancellation.
- Cancellation propagates `CancelledError`; handle cleanup.
- `asyncio.Semaphore` limits concurrency (rate control).
- Profiling async needs loop-aware tools (`yappi`, `aiomonitor`).

---

**Topic 07 of 13** in [Python Advanced](./README.md) · Follow topics in order.

[← 06 — Parallelism](./06-parallelism.md) · [📚 All topics](./README.md) · [08 — Monkey Patching →](./08-monkey-patching.md)

[⬅️ Back to Python Advanced](./README.md)
