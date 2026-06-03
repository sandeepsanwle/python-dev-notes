# 21 — Generators

> Lazy iterators created with `yield`.

> **Learning path:** Topic **21 of 21** · **Previous:** [20 — Iterators](./20-iterators.md) · **Next:** [Python OOP](../02-python-oops/README.md) (after finishing Basics)

## Difficulty Level

- **Beginner / Intermediate**

## 1. Basic Definition

A **generator** is a special function that uses `yield` to produce a sequence of values lazily, automatically implementing the iterator protocol and preserving state between calls.

## 2. Simple Explanation

A generator is a function that **pauses and resumes**. Each time you ask for the next value, it runs until the next `yield`, hands back a value, and freezes — saving memory.

## 3. Why It Is Used

- To handle large or infinite sequences without storing them all in memory.
- To create clean, lazy data pipelines.
- To write iterators with far less boilerplate than a class.

## 4. Key Points

- Defined like a function but uses `yield` instead of `return`.
- Calling it returns a generator object (doesn't run the body yet).
- State (local variables, position) persists between `next()` calls.
- Generator expressions: `(x for x in it)`.
- `yield from` delegates to another iterable.

## 5. Syntax

```python
def gen():
    yield 1
    yield 2

g = gen()
next(g)                 # 1

squares = (x*x for x in range(10))   # generator expression
```

## 6. Example

```python
def countdown(n):
    while n > 0:
        yield n
        n -= 1

for x in countdown(3):
    print(x)            # 3 2 1

# Infinite generator (lazy!)
def naturals():
    n = 1
    while True:
        yield n
        n += 1

import itertools
print(list(itertools.islice(naturals(), 5)))  # [1,2,3,4,5]

# Memory-efficient pipeline
total = sum(x*x for x in range(1_000_000))
```

## 7. Real World Use Case

- Reading and processing huge log files line by line.
- Streaming paginated API data.
- Generating an unbounded sequence of IDs or timestamps.

## 8. Interview Questions

1. **Q:** Generator vs list? **A:** A generator is lazy (one item at a time, low memory); a list is eager and stored fully.
2. **Q:** What does `yield` do? **A:** Produces a value and pauses the function, resuming on the next `next()`.
3. **Q:** What is `yield from`? **A:** Delegates iteration to a sub-iterable/sub-generator.
4. **Q:** Can a generator be reused? **A:** No — once exhausted, create a new one.
5. **Q:** Difference between generator expression and list comprehension? **A:** `()` is lazy; `[]` builds the entire list immediately.

## 9. Common Mistakes

- Iterating a generator twice (it's exhausted after one pass).
- Using `return value` in a generator expecting it to be yielded (it sets `StopIteration.value`).
- Building a list when a generator suffices (memory waste).
- Forgetting generators are single-use.

## 10. Advanced Notes

- Generators support `.send()`, `.throw()`, `.close()` (coroutine-like behavior).
- `yield from` also forwards sent values and return values.
- Generators underpin `asyncio` coroutines historically.
- They enable constant-memory processing of arbitrarily large data.

---

**Topic 21 of 21** in [Python Basics](./README.md) · Follow topics in order.

[← 20 — Iterators](./20-iterators.md) · [📚 All topics](./README.md)

[⬅️ Back to Python Basics](./README.md)
