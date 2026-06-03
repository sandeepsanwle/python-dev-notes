# 12 — Profiling

> Measuring where your code spends time and memory.

> **Learning path:** Topic **12 of 13** · **Previous:** [11 — Metaclasses](./11-metaclasses.md) · **Next:** [13 — Performance Optimization](./13-performance-optimization.md)

## Difficulty Level

- **Advanced**

## 1. Basic Definition

**Profiling** is the measurement of a program's runtime behavior — execution time, call counts, and memory usage — to identify performance bottlenecks using tools like `cProfile`, `timeit`, and `tracemalloc`.

## 2. Simple Explanation

Profiling is **using a stopwatch and a scale on your code** to find which parts are slow or memory-hungry, so you optimize the right thing instead of guessing.

## 3. Why It Is Used

- To find real bottlenecks before optimizing.
- To avoid premature/wasted optimization.
- To track memory usage and leaks.

## 4. Key Points

- "Measure before optimizing" — intuition is often wrong.
- `cProfile` for function-level timing; `timeit` for micro-benchmarks.
- `tracemalloc` for memory; `line_profiler`/`memory_profiler` for line-level.
- Focus on the hottest paths (80/20 rule).
- Visualize with `snakeviz`/`py-spy`.

## 5. Syntax

```python
import cProfile, timeit, tracemalloc
cProfile.run("func()")
timeit.timeit("expr", number=1000)
tracemalloc.start()
```

## 6. Example

```python
import cProfile, timeit

def slow():
    return sum(i*i for i in range(100_000))

cProfile.run("slow()")            # function-level stats

# Micro-benchmark two approaches
t1 = timeit.timeit("sum([i for i in range(1000)])", number=10000)
t2 = timeit.timeit("sum(i for i in range(1000))", number=10000)
print(f"list: {t1:.3f}  gen: {t2:.3f}")
```

## 7. Real World Use Case

- Diagnosing a slow API endpoint.
- Reducing memory in a data pipeline.
- Comparing implementation alternatives objectively.

## 8. Interview Questions

1. **Q:** Why profile before optimizing? **A:** To target actual bottlenecks, not assumptions.
2. **Q:** `cProfile` vs `timeit`? **A:** `cProfile` profiles whole programs by function; `timeit` benchmarks small snippets accurately.
3. **Q:** How to profile memory? **A:** `tracemalloc`, `memory_profiler`.
4. **Q:** What is a sampling profiler? **A:** One that periodically samples the stack (e.g., `py-spy`) with low overhead.
5. **Q:** How to visualize profiles? **A:** `snakeviz`, flame graphs.

## 9. Common Mistakes

- Optimizing without measuring.
- Micro-benchmarking unrealistic scenarios.
- Ignoring profiler overhead skewing results.
- Optimizing cold paths instead of hot ones.

## 10. Advanced Notes

- `py-spy` profiles running processes without code changes.
- `line_profiler` (`@profile`) gives per-line timings.
- Profile in production-like conditions and data sizes.
- Distinguish CPU-bound vs I/O-bound bottlenecks before fixing.

---

**Topic 12 of 13** in [Python Advanced](./README.md) · Follow topics in order.

[← 11 — Metaclasses](./11-metaclasses.md) · [📚 All topics](./README.md) · [13 — Performance Optimization →](./13-performance-optimization.md)

[⬅️ Back to Python Advanced](./README.md)
