# 06 — Parallelism

> Executing multiple tasks at the exact same time.

> **Learning path:** Topic **6 of 13** · **Previous:** [05 — Concurrency](./05-concurrency.md) · **Next:** [07 — Async Programming](./07-async-programming.md)

## Difficulty Level

- **Advanced**

## 1. Basic Definition

**Parallelism** is the simultaneous execution of multiple computations on multiple CPU cores. In Python, it is typically achieved with multiprocessing or native extensions that release the GIL.

## 2. Simple Explanation

Parallelism is **multiple cooks each working their own dish at the same moment** in separate kitchens (cores). Real simultaneous work — ideal for heavy computation.

## 3. Why It Is Used

- To speed up CPU-bound workloads using all cores.
- To process large datasets faster.
- For numerical/scientific computing.

## 4. Key Points

- Requires multiple cores and separate execution contexts.
- `multiprocessing`/`ProcessPoolExecutor` bypass the GIL.
- Native libraries (NumPy, Pandas, PyTorch) parallelize in C.
- Overhead: process spawn + inter-process communication.
- Distinguish from concurrency (structure vs simultaneity).

## 5. Syntax

```python
from concurrent.futures import ProcessPoolExecutor
if __name__ == "__main__":
    with ProcessPoolExecutor() as ex:
        results = list(ex.map(cpu_func, data))
```

## 6. Example

```python
from concurrent.futures import ProcessPoolExecutor
import os

def square(n):
    return n * n

if __name__ == "__main__":
    print("CPUs:", os.cpu_count())
    with ProcessPoolExecutor() as ex:
        print(list(ex.map(square, range(8))))
```

## 7. Real World Use Case

- Batch image processing across cores.
- Monte Carlo simulations.
- Parallel feature extraction in ML pipelines.

## 8. Interview Questions

1. **Q:** Parallelism vs concurrency? **A:** Parallelism executes simultaneously; concurrency interleaves tasks.
2. **Q:** How to achieve parallelism in Python? **A:** Multiprocessing or GIL-releasing native code.
3. **Q:** Why not threads for CPU parallelism? **A:** The GIL serializes Python bytecode.
4. **Q:** Main overhead of multiprocessing? **A:** Process creation and IPC/pickling cost.
5. **Q:** How do NumPy ops parallelize? **A:** Via optimized C/BLAS code that releases the GIL.

## 9. Common Mistakes

- Using parallelism for tiny tasks (overhead dominates).
- Forgetting the `__main__` guard.
- Excessive data transfer between processes.
- Assuming linear speedup (Amdahl's law limits it).

## 10. Advanced Notes

- Shared memory (`shared_memory`, `Array`) reduces copying.
- Vectorization often beats explicit parallelism.
- Distributed frameworks: Dask, Ray, Spark, MPI (`mpi4py`).
- GPU parallelism via CuPy/PyTorch for massive throughput.

---

**Topic 06 of 13** in [Python Advanced](./README.md) · Follow topics in order.

[← 05 — Concurrency](./05-concurrency.md) · [📚 All topics](./README.md) · [07 — Async Programming →](./07-async-programming.md)

[⬅️ Back to Python Advanced](./README.md)
