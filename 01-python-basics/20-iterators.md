# 20 — Iterators

> Objects that produce values one at a time.

> **Learning path:** Topic **20 of 21** · **Previous:** [19 — Lambda Functions](./19-lambda-functions.md) · **Next:** [21 — Generators](./21-generators.md)

## Difficulty Level

- **Beginner / Intermediate**

## 1. Basic Definition

An **iterator** is an object implementing the iterator protocol: `__iter__()` (returns itself) and `__next__()` (returns the next value or raises `StopIteration`).

## 2. Simple Explanation

An iterator is like a **TV remote's "next channel" button** — each press gives you the next item until there are none left. It remembers where it is.

## 3. Why It Is Used

- To traverse collections one element at a time.
- To process data lazily without loading everything into memory.
- It powers `for` loops under the hood.

## 4. Key Points

- **Iterable**: has `__iter__` (lists, strings, dicts). **Iterator**: has `__next__`.
- `iter(obj)` gets an iterator; `next(it)` advances it.
- Iterators are exhausted after one pass.
- `for` loops call `iter()` then `next()` repeatedly.
- `StopIteration` signals the end.

## 5. Syntax

```python
it = iter([1, 2, 3])
next(it)        # 1

class Counter:
    def __init__(self, n): self.i, self.n = 0, n
    def __iter__(self): return self
    def __next__(self):
        if self.i >= self.n: raise StopIteration
        self.i += 1
        return self.i
```

## 6. Example

```python
nums = [10, 20, 30]
it = iter(nums)
print(next(it))     # 10
print(next(it))     # 20

# Custom iterator
class CountDown:
    def __init__(self, start): self.current = start
    def __iter__(self): return self
    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1

for n in CountDown(3):
    print(n)        # 3 2 1
```

## 7. Real World Use Case

- Streaming rows from a database cursor.
- Reading a large file lazily.
- Paginating through API results.

## 8. Interview Questions

1. **Q:** Iterable vs iterator? **A:** Iterable has `__iter__`; iterator additionally has `__next__` and tracks state.
2. **Q:** What signals the end of iteration? **A:** Raising `StopIteration`.
3. **Q:** Can you reuse an exhausted iterator? **A:** No — create a new one.
4. **Q:** How does a `for` loop work internally? **A:** It calls `iter()` then repeatedly `next()` until `StopIteration`.
5. **Q:** Iterator vs generator? **A:** Generators are a concise way to create iterators using `yield`.

## 9. Common Mistakes

- Reusing an exhausted iterator and getting nothing.
- Forgetting to raise `StopIteration` (infinite loop).
- Confusing iterable and iterator.
- Calling `next()` without handling `StopIteration` outside a loop.

## 10. Advanced Notes

- `itertools` provides composable iterators (`count`, `cycle`, `islice`, `chain`).
- Iterators enable lazy, memory-efficient pipelines.
- `next(it, default)` avoids `StopIteration` by returning a default.
- The iterator protocol underlies comprehensions, unpacking, and `for`.

---

**Topic 20 of 21** in [Python Basics](./README.md) · Follow topics in order.

[← 19 — Lambda Functions](./19-lambda-functions.md) · [📚 All topics](./README.md) · [21 — Generators →](./21-generators.md)

[⬅️ Back to Python Basics](./README.md)
