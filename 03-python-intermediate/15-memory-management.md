# 15 — Memory Management

> How Python allocates and frees memory.

> **Learning path:** Topic **15 of 15** · **Previous:** [14 — Asyncio](./14-asyncio.md) · **Next:** [Python Advanced](../04-python-advanced/README.md)

## Difficulty Level

- **Intermediate / Advanced**

## 1. Basic Definition

**Memory management** in Python is handled automatically by the interpreter using reference counting plus a cyclic garbage collector, along with private heap management for objects.

## 2. Simple Explanation

Python **cleans up after itself**. It counts how many names point to each object; when the count hits zero (and no cycles remain), the memory is freed automatically — no manual `free()` needed.

## 3. Why It Is Used

- To free unused memory automatically and prevent leaks.
- To let developers focus on logic, not allocation.
- To handle complex object graphs (cycles).

## 4. Key Points

- CPython uses **reference counting** as the primary mechanism.
- A **cyclic garbage collector** (`gc` module) handles reference cycles.
- `sys.getrefcount(obj)` shows references; `id()` shows identity.
- Memory leaks still happen via lingering references (caches, globals).
- Small ints and short strings are cached/interned.

## 5. Syntax

```python
import sys, gc
sys.getrefcount(obj)
gc.collect()                 # force a collection
gc.disable()                 # disable cyclic GC
```

## 6. Example

```python
import sys, gc

a = [1, 2, 3]
b = a
print(sys.getrefcount(a))    # >= 3 (a, b, argument)

del b
# reference cycle
x = {}
x["self"] = x
del x
gc.collect()                 # reclaims the cycle
```

## 7. Real World Use Case

- Diagnosing memory growth in a long-running server.
- Tuning GC for latency-sensitive applications.
- Avoiding leaks from unbounded caches.

## 8. Interview Questions

1. **Q:** How does Python manage memory? **A:** Reference counting plus a cyclic garbage collector.
2. **Q:** What is a reference cycle? **A:** Objects referencing each other so refcounts never reach zero; the GC handles them.
3. **Q:** What is interning? **A:** Caching of small ints/strings so identical values share one object.
4. **Q:** Can Python still leak memory? **A:** Yes — via lingering references (global caches, unclosed resources).
5. **Q:** How to free memory immediately? **A:** Remove references (`del`) and optionally `gc.collect()`.

## 9. Common Mistakes

- Holding references in global caches/lists indefinitely.
- Assuming `del` frees memory immediately (only drops a reference).
- Creating unintended reference cycles.
- Loading huge data fully instead of streaming.

## 10. Advanced Notes

- `weakref` avoids keeping objects alive (caches, observers).
- `tracemalloc` and `objgraph` help profile memory.
- `__slots__` reduces per-instance memory by avoiding `__dict__`.
- Generational GC tunable via `gc.set_threshold`.

---

**Topic 15 of 15** in [Python Intermediate](./README.md) · Follow topics in order.

[← 14 — Asyncio](./14-asyncio.md) · [📚 All topics](./README.md)

[⬅️ Back to Python Intermediate](./README.md)
