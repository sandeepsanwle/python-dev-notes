# 13 — Multiprocessing

> True parallelism with multiple processes.

> **Learning path:** Topic **13 of 15** · **Previous:** [12 — Multithreading](./12-multithreading.md) · **Next:** [14 — Asyncio](./14-asyncio.md)

## Difficulty Level

- **Intermediate**

## 1. Basic Definition

**Multiprocessing** runs code across multiple OS processes, each with its own Python interpreter and memory, bypassing the GIL to achieve true parallel execution on multiple CPU cores.

## 2. Simple Explanation

Instead of one cook (one process), you hire **several cooks in separate kitchens**. Each works on a CPU core simultaneously — perfect for heavy computation.

## 3. Why It Is Used

- To parallelize CPU-bound tasks (math, data processing).
- To utilize all CPU cores.
- To bypass the GIL limitation.

## 4. Key Points

- Use `multiprocessing.Process`/`Pool` or `ProcessPoolExecutor`.
- Each process has separate memory → data is pickled between them.
- Higher overhead than threads (process creation, IPC).
- Use for CPU-bound; threads for I/O-bound.
- Guard with `if __name__ == "__main__":` (especially on Windows).

## 5. Syntax

```python
from concurrent.futures import ProcessPoolExecutor
if __name__ == "__main__":
    with ProcessPoolExecutor() as ex:
        results = list(ex.map(cpu_task, data))
```

## 6. Example

```python
from concurrent.futures import ProcessPoolExecutor
import math

def heavy(n):
    return sum(math.sqrt(i) for i in range(n))

if __name__ == "__main__":
    inputs = [10_000_00] * 4
    with ProcessPoolExecutor() as ex:
        results = list(ex.map(heavy, inputs))
    print(len(results))   # 4
```

## 7. Real World Use Case

- Image/video processing across cores.
- Parallel data transformations in ETL.
- Scientific simulations and ML preprocessing.

## 8. Interview Questions

1. **Q:** When to use multiprocessing? **A:** For CPU-bound work needing true parallelism.
2. **Q:** Why does it bypass the GIL? **A:** Each process has its own interpreter and GIL.
3. **Q:** How is data shared between processes? **A:** Via pickling/IPC, shared memory, or `Manager` objects.
4. **Q:** Multiprocessing vs threading? **A:** Processes = parallel CPU, isolated memory; threads = concurrent I/O, shared memory.
5. **Q:** Why guard with `__main__`? **A:** To prevent recursive process spawning on spawn-based platforms.

## 9. Common Mistakes

- Forgetting the `__main__` guard (infinite spawning on Windows).
- Passing unpicklable objects to workers.
- Using it for I/O-bound tasks (overhead not worth it).
- Sharing mutable state without proper synchronization.

## 10. Advanced Notes

- `multiprocessing.shared_memory` enables zero-copy sharing.
- Start methods: `spawn`, `fork`, `forkserver` differ by platform.
- `Pool.map` vs `imap` (lazy) vs `apply_async`.
- For distributed parallelism, consider Dask, Ray, or Celery.

---

**Topic 13 of 15** in [Python Intermediate](./README.md) · Follow topics in order.

[← 12 — Multithreading](./12-multithreading.md) · [📚 All topics](./README.md) · [14 — Asyncio →](./14-asyncio.md)

[⬅️ Back to Python Intermediate](./README.md)
