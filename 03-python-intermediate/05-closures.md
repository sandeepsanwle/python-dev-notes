# 05 — Closures

> Functions that remember their enclosing scope.

> **Learning path:** Topic **5 of 15** · **Previous:** [04 — CSV Handling](./04-csv-handling.md) · **Next:** [06 — Decorators](./06-decorators.md)

## Difficulty Level

- **Intermediate**

## 1. Basic Definition

A **closure** is a nested function that captures and remembers variables from its enclosing scope even after the outer function has finished executing.

## 2. Simple Explanation

A closure is a function that **carries a backpack** of variables from where it was created. Even when the outer function is long gone, the inner function still has access to those values.

## 3. Why It Is Used

- To create function factories with preset configuration.
- To maintain private state without classes.
- To implement decorators and callbacks.

## 4. Key Points

- Requires a nested function referencing an enclosing variable.
- The enclosing function returns the inner function.
- Captured variables are stored in `__closure__` cells.
- Use `nonlocal` to modify captured variables.
- Captures by reference (late binding).

## 5. Syntax

```python
def outer(x):
    def inner(y):
        return x + y     # x is captured
    return inner
```

## 6. Example

```python
def multiplier(factor):
    def multiply(n):
        return n * factor
    return multiply

double = multiplier(2)
triple = multiplier(3)
print(double(5))    # 10
print(triple(5))    # 15

# Private counter via closure
def make_counter():
    count = 0
    def increment():
        nonlocal count
        count += 1
        return count
    return increment

c = make_counter()
print(c(), c(), c())   # 1 2 3
```

## 7. Real World Use Case

- Configurable callbacks (e.g., a formatter with preset options).
- Memoization and decorators.
- Encapsulating state in event-driven code.

## 8. Interview Questions

1. **Q:** What is a closure? **A:** An inner function that retains access to its enclosing scope's variables.
2. **Q:** How to modify a captured variable? **A:** Declare it `nonlocal`.
3. **Q:** What is the late-binding closure pitfall? **A:** Closures capture variables by reference, so loop closures may all see the final value.
4. **Q:** Where are captured variables stored? **A:** In closure cells, accessible via `func.__closure__`.
5. **Q:** Closure vs class? **A:** Both encapsulate state; closures are lighter for simple state, classes for richer behavior.

## 9. Common Mistakes

- Late binding in loops: `[lambda: i for i in range(3)]` all return `2`.
- Forgetting `nonlocal` and getting `UnboundLocalError`.
- Capturing large objects unintentionally (memory).
- Overusing closures where a class is clearer.

## 10. Advanced Notes

- Fix late binding with default args: `lambda i=i: i`.
- Closures power decorators, partials, and memoizers.
- `__closure__` cells reveal captured values.
- Functional patterns (currying, partial application) build on closures.

---

**Topic 05 of 15** in [Python Intermediate](./README.md) · Follow topics in order.

[← 04 — CSV Handling](./04-csv-handling.md) · [📚 All topics](./README.md) · [06 — Decorators →](./06-decorators.md)

[⬅️ Back to Python Intermediate](./README.md)
