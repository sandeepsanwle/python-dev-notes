# 12 — Multithreading

> Running multiple threads for I/O-bound work.

> **Learning path:** Topic **12 of 15** · **Previous:** [11 — Serialization](./11-serialization.md) · **Next:** [13 — Multiprocessing](./13-multiprocessing.md)

## Difficulty Level

- **Intermediate**

## 1. Basic Definition

**Multithreading** runs multiple threads within a single process, sharing memory. In CPython, the Global Interpreter Lock (GIL) limits threads to one executing Python bytecode at a time, making threads ideal for I/O-bound (not CPU-bound) tasks.

## 2. Simple Explanation

Threads are like **one cook juggling several dishes** — while one dish simmers (waiting on I/O), the cook works on another. Great for waiting tasks, not for heavy number-crunching.

## 3. Why It Is Used

- To overlap I/O waits (network, disk) and improve throughput.
- To keep UIs responsive.
- For concurrent tasks that mostly wait.

## 4. Key Points

- Use `threading.Thread` or `concurrent.futures.ThreadPoolExecutor`.
- Threads share memory → need locks to avoid race conditions.
- The GIL prevents true parallel CPU execution.
- Best for I/O-bound work; use multiprocessing for CPU-bound.
- Synchronize with `Lock`, `Event`, `Queue`.

## 5. Syntax

```python
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(max_workers=5) as ex:
    results = ex.map(task, items)
```

## 6. Example

```python
import threading, time

def worker(name):
    print(f"{name} start")
    time.sleep(1)             # simulates I/O wait
    print(f"{name} done")

threads = [threading.Thread(target=worker, args=(f"T{i}",)) for i in range(3)]
for t in threads: t.start()
for t in threads: t.join()

# Lock to protect shared state
counter = 0
lock = threading.Lock()
def increment():
    global counter
    with lock:
        counter += 1
```

## 7. Real World Use Case

- Downloading many URLs concurrently.
- Handling multiple client connections in a server.
- Background tasks while keeping a GUI responsive.

## 8. Interview Questions

1. **Q:** When is multithreading effective in Python? **A:** For I/O-bound tasks, not CPU-bound (due to the GIL).
2. **Q:** What is a race condition? **A:** When threads access shared data concurrently, causing unpredictable results.
3. **Q:** How to prevent races? **A:** Use locks/semaphores or thread-safe `Queue`.
4. **Q:** Thread vs process? **A:** Threads share memory (lighter); processes are isolated (true parallelism).
5. **Q:** What does `join()` do? **A:** Blocks until the thread finishes.

## 9. Common Mistakes

- Expecting CPU speedups from threads (GIL blocks that).
- Forgetting locks → race conditions.
- Deadlocks from acquiring locks in inconsistent order.
- Not joining threads / leaking them.

## 10. Advanced Notes

- `queue.Queue` is thread-safe for producer/consumer patterns.
- `threading.local()` provides per-thread storage.
- Python 3.13+ offers an experimental free-threaded (no-GIL) build.
- Prefer `concurrent.futures` over raw threads for pools.

---

**Topic 12 of 15** in [Python Intermediate](./README.md) · Follow topics in order.

[← 11 — Serialization](./11-serialization.md) · [📚 All topics](./README.md) · [13 — Multiprocessing →](./13-multiprocessing.md)

[⬅️ Back to Python Intermediate](./README.md)
