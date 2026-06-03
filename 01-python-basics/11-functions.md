# 11 — Functions

> Reusable, named blocks of code.

> **Learning path:** Topic **11 of 21** · **Previous:** [10 — Loops](./10-loops.md) · **Next:** [12 — Arguments](./12-arguments.md)

## Difficulty Level

- **Beginner**

## 1. Basic Definition

A **function** is a named, reusable block of code that performs a specific task, optionally accepting inputs (parameters) and returning an output. Defined with `def`.

## 2. Simple Explanation

A function is like a **kitchen recipe** — give it ingredients (arguments), follow the steps, and get a dish (return value). Write it once, use it many times.

## 3. Why It Is Used

- To avoid repeating code (DRY principle).
- To organize logic into testable, named units.
- To abstract complexity behind a simple call.

## 4. Key Points

- Define with `def name(params):`, call with `name(args)`.
- `return` sends a value back; without it, returns `None`.
- Functions are **first-class objects** — pass them around, store in variables.
- Use docstrings to document behavior.
- Keep functions small and single-purpose.

## 5. Syntax

```python
def function_name(param1, param2):
    """Docstring describing the function."""
    result = param1 + param2
    return result
```

## 6. Example

```python
def greet(name, greeting="Hello"):
    """Return a greeting message."""
    return f"{greeting}, {name}!"

print(greet("Asha"))             # Hello, Asha!
print(greet("Ravi", "Hi"))       # Hi, Ravi!

# Functions are objects
def square(x): return x * x
funcs = [square]
print(funcs[0](5))               # 25
```

## 7. Real World Use Case

- A `validate_email(email)` utility reused across an app.
- A `calculate_tax(amount)` business-logic function.
- Callback functions passed to event handlers.

## 8. Interview Questions

1. **Q:** What does a function return without `return`? **A:** `None`.
2. **Q:** What does "first-class function" mean? **A:** Functions can be assigned, passed, and returned like any object.
3. **Q:** Pass by value or reference? **A:** Pass by object reference — mutable args can be modified in place.
4. **Q:** What is a docstring? **A:** A string literal at the start of a function used for documentation, accessible via `__doc__`.
5. **Q:** Difference between parameter and argument? **A:** Parameter is the name in the definition; argument is the value passed.

## 9. Common Mistakes

- Mutable default arguments (`def f(x=[])`) shared across calls.
- Forgetting `return`, then using the `None` result.
- Doing too much in one function (low cohesion).
- Relying on side effects instead of return values.

## 10. Advanced Notes

- Functions support `*args`, `**kwargs`, keyword-only and positional-only params (see Arguments).
- Closures capture enclosing variables; decorators wrap functions.
- Type hints improve clarity: `def add(a: int, b: int) -> int:`.
- `functools` (`lru_cache`, `partial`, `wraps`) extends function behavior.

---

**Topic 11 of 21** in [Python Basics](./README.md) · Follow topics in order.

[← 10 — Loops](./10-loops.md) · [📚 All topics](./README.md) · [12 — Arguments →](./12-arguments.md)

[⬅️ Back to Python Basics](./README.md)
