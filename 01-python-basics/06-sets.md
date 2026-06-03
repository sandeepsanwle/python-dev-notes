# 06 — Sets

> Unordered collections of unique, hashable items.

> **Learning path:** Topic **6 of 21** · **Previous:** [05 — Tuples](./05-tuples.md) · **Next:** [07 — Dictionaries](./07-dictionaries.md)

## Difficulty Level

- **Beginner**

## 1. Basic Definition

A **set** is an unordered, mutable collection of unique, hashable elements. It is backed by a hash table, giving O(1) average membership tests.

## 2. Simple Explanation

A set is like a **bag of unique stickers** — no duplicates allowed and no particular order. Great for answering "have I seen this before?" quickly.

## 3. Why It Is Used

- To remove duplicates from a collection.
- For fast membership testing (`x in s`).
- For mathematical set operations: union, intersection, difference.

## 4. Key Points

- Unordered, mutable, no duplicates, elements must be hashable.
- Create with `{1, 2, 3}` or `set()` (NOT `{}` — that's a dict).
- Operations: `|` union, `&` intersection, `-` difference, `^` symmetric difference.
- `frozenset` is the immutable, hashable version.

## 5. Syntax

```python
s = {1, 2, 3}
empty = set()            # {} is an empty dict!
s.add(4)
s.discard(2)             # no error if missing
a | b   # union
a & b   # intersection
```

## 6. Example

```python
nums = [1, 2, 2, 3, 3, 3]
unique = set(nums)
print(unique)            # {1, 2, 3}

a = {1, 2, 3}
b = {2, 3, 4}
print(a & b)             # {2, 3}  intersection
print(a | b)             # {1, 2, 3, 4} union
print(a - b)             # {1} difference
print(5 in a)            # False (fast lookup)
```

## 7. Real World Use Case

- De-duplicating email addresses from a mailing list.
- Finding common tags between two articles (intersection).
- Tracking visited URLs in a web crawler.

## 8. Interview Questions

1. **Q:** Why are sets fast for membership tests? **A:** Hash-table backing gives O(1) average lookup.
2. **Q:** Can a set contain a list? **A:** No — lists are unhashable. Use a tuple instead.
3. **Q:** How to create an empty set? **A:** `set()`; `{}` makes a dict.
4. **Q:** Difference between `discard` and `remove`? **A:** `remove` raises `KeyError` if missing; `discard` does not.
5. **Q:** What is a `frozenset`? **A:** An immutable, hashable set usable as a dict key or set element.

## 9. Common Mistakes

- Using `{}` expecting an empty set.
- Relying on insertion order (sets are unordered).
- Trying to add unhashable items (lists, dicts).
- Indexing a set (`s[0]`) → `TypeError`.

## 10. Advanced Notes

- Set operations have predictable complexities; intersection iterates the smaller set.
- `frozenset` enables sets of sets.
- Set comprehensions: `{x*x for x in range(5)}`.
- Underlying hash collisions can degrade performance in pathological cases.

---

**Topic 06 of 21** in [Python Basics](./README.md) · Follow topics in order.

[← 05 — Tuples](./05-tuples.md) · [📚 All topics](./README.md) · [07 — Dictionaries →](./07-dictionaries.md)

[⬅️ Back to Python Basics](./README.md)
