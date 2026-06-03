# 06 — Decorators

> Functions that modify other functions.

> **Learning path:** Topic **6 of 15** · **Previous:** [05 — Closures](./05-closures.md) · **Next:** [07 — Context Managers](./07-context-managers.md)

## Difficulty Level

- **Intermediate**

## 1. Basic Definition

A **decorator** is a callable that takes a function (or class) and returns a modified version of it, enabling reusable behavior to be layered on without changing the original code. Applied with the `@` syntax.

## 2. Simple Explanation

A decorator is like **gift wrapping** for a function — it wraps extra behavior (logging, timing, auth checks) around your function while keeping the original intact.

## 3. Why It Is Used

- To add cross-cutting concerns (logging, caching, timing, auth) cleanly.
- To follow DRY by reusing wrapping logic.
- To extend behavior without modifying the wrapped function.

## 4. Key Points

- `@decorator` above `def` is sugar for `func = decorator(func)`.
- Use `functools.wraps` to preserve the original function's metadata.
- Decorators can accept arguments (decorator factories).
- They rely on closures and first-class functions.
- Can decorate functions, methods, and classes.

## 5. Syntax

```python
import functools

def my_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # before
        result = func(*args, **kwargs)
        # after
        return result
    return wrapper

@my_decorator
def greet(): ...
```

## 6. Example

```python
import functools, time

def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"{func.__name__} took {time.perf_counter()-start:.4f}s")
        return result
    return wrapper

@timer
def slow():
    time.sleep(0.5)
    return "done"

slow()    # slow took 0.50xx s

# Decorator with arguments
def repeat(n):
    def deco(func):
        @functools.wraps(func)
        def wrapper(*a, **k):
            for _ in range(n):
                func(*a, **k)
        return wrapper
    return deco

@repeat(3)
def hi(): print("hi")
```

## 7. Real World Use Case

- Flask/Django route decorators (`@app.route`, `@login_required`).
- `functools.lru_cache` for memoization.
- Retry, rate-limiting, and authorization wrappers.

## 8. Interview Questions

1. **Q:** What is a decorator? **A:** A callable that wraps and returns a modified function/class.
2. **Q:** Why use `functools.wraps`? **A:** To preserve the wrapped function's `__name__`, `__doc__`, etc.
3. **Q:** How do decorators with arguments work? **A:** An outer factory returns the actual decorator (three nested levels).
4. **Q:** Can you stack decorators? **A:** Yes; they apply bottom-up (closest to `def` first).
5. **Q:** What's a real built-in decorator? **A:** `@staticmethod`, `@classmethod`, `@property`, `@lru_cache`.

## 9. Common Mistakes

- Forgetting `functools.wraps` (loses metadata).
- Not forwarding `*args, **kwargs`.
- Confusing decorator-with-args (needs an extra layer).
- Decorating at import time with heavy side effects.

## 10. Advanced Notes

- Class-based decorators implement `__call__`.
- Decorators can register functions (plugin patterns).
- Parametrized decorators are decorator factories.
- `functools.cache`, `lru_cache`, and `singledispatch` are powerful stdlib decorators.

---

**Topic 06 of 15** in [Python Intermediate](./README.md) · Follow topics in order.

[← 05 — Closures](./05-closures.md) · [📚 All topics](./README.md) · [07 — Context Managers →](./07-context-managers.md)

[⬅️ Back to Python Intermediate](./README.md)
