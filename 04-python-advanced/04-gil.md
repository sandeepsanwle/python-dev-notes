# 04 — GIL

> Why CPython threads can't run Python in true parallel.

> **Learning path:** Topic **4 of 13** · **Previous:** [03 — Pydantic](./03-pydantic.md) · **Next:** [05 — Concurrency](./05-concurrency.md)

## Difficulty Level

- **Advanced**

## 1. Basic Definition

The **Global Interpreter Lock (GIL)** is a mutex in CPython that allows only one thread to execute Python bytecode at a time, simplifying memory management (reference counting) at the cost of multi-core Python parallelism.

## 2. Simple Explanation

The GIL is a **single microphone** in a room of speakers (threads): only one can talk (run Python) at a time. They take turns quickly, so I/O waits overlap — but heavy computation can't truly run in parallel.

## 3. Why It Is Used

- To make CPython's reference counting thread-safe without fine-grained locks.
- To simplify the interpreter and C extension development.
- It improves single-threaded performance.

## 4. Key Points

- Only affects CPython (not Jython, IronPython; PyPy has its own).
- Threads are still useful for **I/O-bound** work (GIL released during I/O).
- For **CPU-bound** parallelism, use multiprocessing.
- The GIL is released periodically and during blocking calls.
- Python 3.13+ has an experimental free-threaded (no-GIL) build.

## 5. Syntax

```python
# No syntax; it's an interpreter mechanism.
# Work around it:
from concurrent.futures import ProcessPoolExecutor   # CPU-bound
from concurrent.futures import ThreadPoolExecutor     # I/O-bound
```

## 6. Example

```python
import time, threading

def cpu_task():
    count = 0
    for _ in range(10_000_000):
        count += 1

# Two threads do NOT speed up CPU work due to the GIL
start = time.perf_counter()
t1 = threading.Thread(target=cpu_task)
t2 = threading.Thread(target=cpu_task)
t1.start(); t2.start(); t1.join(); t2.join()
print(f"Threaded: {time.perf_counter()-start:.2f}s")
# Roughly same as running sequentially — use multiprocessing instead.
```

## 7. Real World Use Case

- Choosing multiprocessing for CPU-heavy data processing.
- Using threads for concurrent network requests (GIL released on I/O).
- Offloading CPU work to C extensions that release the GIL (NumPy).

## 8. Interview Questions

1. **Q:** What is the GIL? **A:** A lock allowing only one thread to run Python bytecode at a time in CPython.
2. **Q:** Why does it exist? **A:** To make reference counting thread-safe and simplify the interpreter.
3. **Q:** Does the GIL prevent all parallelism? **A:** No — multiprocessing and GIL-releasing C extensions achieve parallelism.
4. **Q:** Is the GIL released during I/O? **A:** Yes, allowing threads to overlap I/O waits.
5. **Q:** How to do CPU-bound parallelism? **A:** Use `multiprocessing`/`ProcessPoolExecutor` or native extensions.

## 9. Common Mistakes

- Expecting threads to speed up CPU-bound code.
- Blaming the GIL for I/O-bound performance (threads/async help there).
- Assuming all Python implementations have a GIL.
- Ignoring that NumPy/C code can release the GIL.

## 10. Advanced Notes

- Free-threaded CPython (PEP 703) is experimental in 3.13.
- C extensions can `Py_BEGIN_ALLOW_THREADS` to release the GIL.
- Sub-interpreters (PEP 684) offer per-interpreter GILs.
- The GIL switches based on a time interval (`sys.setswitchinterval`).

---

**Topic 04 of 13** in [Python Advanced](./README.md) · Follow topics in order.

[← 03 — Pydantic](./03-pydantic.md) · [📚 All topics](./README.md) · [05 — Concurrency →](./05-concurrency.md)

[⬅️ Back to Python Advanced](./README.md)
