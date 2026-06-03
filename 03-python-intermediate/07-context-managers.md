# 07 — Context Managers

> Reliable setup and teardown with `with`.

> **Learning path:** Topic **7 of 15** · **Previous:** [06 — Decorators](./06-decorators.md) · **Next:** [08 — Regex](./08-regex.md)

## Difficulty Level

- **Intermediate**

## 1. Basic Definition

A **context manager** is an object defining `__enter__` and `__exit__` methods, enabling the `with` statement to manage setup and guaranteed cleanup of resources.

## 2. Simple Explanation

A context manager is an **automatic janitor**: `with` opens a resource, lets you use it, and guarantees it gets cleaned up (closed/released) even if an error happens.

## 3. Why It Is Used

- To guarantee resource cleanup (files, locks, connections).
- To avoid leaks and forgotten `close()` calls.
- To wrap setup/teardown logic cleanly.

## 4. Key Points

- `with obj as x:` calls `obj.__enter__()` (returns `x`) and `obj.__exit__()` on exit.
- `__exit__` runs even on exceptions; returning `True` suppresses them.
- `contextlib.contextmanager` builds one from a generator with `yield`.
- Multiple managers: `with a() as x, b() as y:`.
- Files, locks, DB sessions are common managers.

## 5. Syntax

```python
class Resource:
    def __enter__(self):
        return self
    def __exit__(self, exc_type, exc_val, exc_tb):
        cleanup()
        return False   # don't suppress exceptions
```

## 6. Example

```python
from contextlib import contextmanager
import time

class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self
    def __exit__(self, *exc):
        print(f"Elapsed: {time.perf_counter()-self.start:.4f}s")

with Timer():
    sum(range(1_000_000))

# Generator-based context manager
@contextmanager
def open_file(path):
    f = open(path, "w")
    try:
        yield f
    finally:
        f.close()

with open_file("x.txt") as f:
    f.write("hi")
```

## 7. Real World Use Case

- `with open(...)` for files.
- Database transactions (commit/rollback).
- Acquiring/releasing thread locks.
- Temporarily changing settings then restoring.

## 8. Interview Questions

1. **Q:** What methods define a context manager? **A:** `__enter__` and `__exit__`.
2. **Q:** Does `__exit__` run on exceptions? **A:** Yes; returning `True` suppresses the exception.
3. **Q:** How to write one with a generator? **A:** Use `@contextlib.contextmanager` with a single `yield`.
4. **Q:** Why use `with` for files? **A:** Guarantees closing even if errors occur.
5. **Q:** What is `contextlib.suppress`? **A:** A context manager that ignores specified exceptions.

## 9. Common Mistakes

- Forgetting `try/finally` around `yield` in generator managers.
- Returning `True` from `__exit__` accidentally swallowing errors.
- Not using `with` and leaking resources.
- Doing heavy logic in `__enter__` without cleanup safety.

## 10. Advanced Notes

- `contextlib.ExitStack` manages a dynamic number of context managers.
- Async context managers use `__aenter__`/`__aexit__` with `async with`.
- `contextlib.closing` adapts objects with a `close()` method.
- Reentrant and reusable context managers require careful state handling.

---

**Topic 07 of 15** in [Python Intermediate](./README.md) · Follow topics in order.

[← 06 — Decorators](./06-decorators.md) · [📚 All topics](./README.md) · [08 — Regex →](./08-regex.md)

[⬅️ Back to Python Intermediate](./README.md)
