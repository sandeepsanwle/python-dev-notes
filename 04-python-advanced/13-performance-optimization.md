# 13 — Performance Optimization

> Making Python code faster and leaner.

> **Learning path:** Topic **13 of 13** · **Previous:** [12 — Profiling](./12-profiling.md) · **Next:** [Interview Preparation](../07-interview-preparation/README.md)

## Difficulty Level

- **Advanced**

## 1. Basic Definition

**Performance optimization** is the systematic process of improving a program's speed and resource usage through better algorithms, data structures, caching, vectorization, and appropriate concurrency.

## 2. Simple Explanation

It's **tuning your code like a race car** — using the right algorithm, the right container, caching repeated work, and the right tools so it runs faster with less memory.

## 3. Why It Is Used

- To meet latency/throughput requirements.
- To reduce infrastructure costs.
- To handle larger data and traffic.

## 4. Key Points

- Algorithmic complexity (Big-O) matters most.
- Choose the right data structure (set/dict for lookups).
- Cache with `functools.lru_cache`; avoid recomputation.
- Vectorize with NumPy/Pandas; avoid Python-level loops on big data.
- Profile first; optimize the proven hot path.

## 5. Syntax

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n-1) + fib(n-2)
```

## 6. Example

```python
from functools import lru_cache
import time

# Slow: repeated work
def fib_slow(n):
    return n if n < 2 else fib_slow(n-1) + fib_slow(n-2)

# Fast: memoized
@lru_cache(maxsize=None)
def fib_fast(n):
    return n if n < 2 else fib_fast(n-1) + fib_fast(n-2)

print(fib_fast(35))    # instant vs seconds for fib_slow

# Membership: list O(n) vs set O(1)
big = set(range(1_000_000))
print(999_999 in big)  # O(1)
```

## 7. Real World Use Case

- Speeding up an API endpoint with caching.
- Vectorizing data transformations in analytics.
- Replacing O(n²) logic with hashing/sorting.

## 8. Interview Questions

1. **Q:** First step in optimization? **A:** Profile to find the real bottleneck.
2. **Q:** Why prefer sets/dicts for lookups? **A:** O(1) average vs O(n) for lists.
3. **Q:** What is memoization? **A:** Caching function results to avoid recomputation (`lru_cache`).
4. **Q:** Why is NumPy faster than loops? **A:** Vectorized C operations avoid Python interpreter overhead.
5. **Q:** When to use C extensions/Cython? **A:** When pure-Python hot loops remain the bottleneck.

## 9. Common Mistakes

- Premature optimization without profiling.
- String concatenation in loops (use `join`).
- Repeated attribute/global lookups in tight loops.
- Choosing the wrong data structure.

## 10. Advanced Notes

- `__slots__` reduces memory for many small objects.
- JIT/compilation: Cython, Numba, PyPy, mypyc.
- Batch I/O and database queries (avoid N+1).
- Use generators for streaming; cache expensive calls.

---

**Topic 13 of 13** in [Python Advanced](./README.md) · Follow topics in order.

[← 12 — Profiling](./12-profiling.md) · [📚 All topics](./README.md)

[⬅️ Back to Python Advanced](./README.md)
