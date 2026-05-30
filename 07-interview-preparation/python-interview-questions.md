# 🐍 Python Interview Questions

> Core Python questions frequently asked in interviews, with concise answers.

## 🟢 Fundamentals

1. **Is Python compiled or interpreted?**
   Python compiles source to bytecode, which the interpreter (CPython VM) executes. So it's both — compiled to bytecode, then interpreted.

2. **Mutable vs immutable types?**
   Mutable can change in place (`list`, `dict`, `set`); immutable cannot (`int`, `str`, `tuple`, `frozenset`). Immutables are hashable.

3. **`is` vs `==`?**
   `==` compares values; `is` compares identity (same object in memory).

4. **What is the difference between a list and a tuple?**
   Lists are mutable, tuples immutable (and hashable). Tuples are slightly faster and usable as dict keys.

5. **How is memory managed in Python?**
   Reference counting plus a cyclic garbage collector, with a private heap managed by the interpreter.

6. **What are `*args` and `**kwargs`?**
   `*args` collects extra positional arguments into a tuple; `**kwargs` collects extra keyword arguments into a dict.

7. **Shallow vs deep copy?**
   Shallow copy duplicates the container but shares nested objects; deep copy (`copy.deepcopy`) recursively copies everything.

## 🟡 Intermediate

8. **What is a decorator?**
   A callable that wraps a function/class to extend behavior without modifying it; applied with `@`.

9. **What is a generator and why use it?**
   A function using `yield` to produce values lazily — memory-efficient for large/infinite sequences.

10. **Explain the GIL.**
    A mutex allowing one thread to run Python bytecode at a time in CPython. Limits CPU-bound threading; use multiprocessing for parallelism.

11. **`@staticmethod` vs `@classmethod`?**
    `classmethod` receives `cls` (class); `staticmethod` receives neither — just namespaced.

12. **What are closures?**
    Inner functions that capture variables from their enclosing scope, remembering them after the outer function returns.

13. **What is duck typing?**
    Using an object based on its behavior/methods rather than its explicit type ("if it quacks like a duck...").

14. **What does `if __name__ == "__main__"` do?**
    Code under it runs only when the file is executed directly, not when imported.

15. **List comprehension vs generator expression?**
    `[ ]` builds the whole list eagerly; `( )` produces items lazily, saving memory.

## 🔴 Advanced

16. **What is the difference between `__new__` and `__init__`?**
    `__new__` creates the instance; `__init__` initializes it.

17. **Explain the MRO.**
    Method Resolution Order — the sequence Python searches base classes (C3 linearization), inspectable via `Class.__mro__`.

18. **What are metaclasses?**
    Classes whose instances are classes; they control class creation (`type` by default).

19. **How does `asyncio` differ from threading?**
    asyncio is single-threaded cooperative concurrency (great for I/O); threads are preemptive and share memory.

20. **What are descriptors?**
    Objects defining `__get__`/`__set__`/`__delete__` to control attribute access; power `property`, methods, etc.

21. **How would you optimize slow Python code?**
    Profile first; improve algorithms/data structures; cache (`lru_cache`); vectorize (NumPy); use multiprocessing for CPU work; consider Cython/PyPy.

## 🧩 Coding Patterns (practice)

```python
# Reverse a string
s[::-1]

# Count word frequency
from collections import Counter
Counter(text.split())

# Remove duplicates preserving order
list(dict.fromkeys(items))

# Flatten a nested list
[x for sub in nested for x in sub]

# Two-sum (hash map)
def two_sum(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        if target - n in seen:
            return [seen[target - n], i]
        seen[n] = i
```

## 📌 Rapid-Fire

- **What does `zip` do?** Pairs elements from multiple iterables.
- **`enumerate`?** Yields `(index, value)` pairs.
- **`map`/`filter`?** Apply a function / filter items lazily.
- **`lambda`?** Anonymous single-expression function.
- **`with` statement?** Context manager for setup/cleanup.

---

[⬅️ Back to Interview Prep](./README.md)
