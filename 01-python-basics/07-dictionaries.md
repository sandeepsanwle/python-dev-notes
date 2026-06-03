# 07 — Dictionaries

> Key-value mappings with fast lookups.

> **Learning path:** Topic **7 of 21** · **Previous:** [06 — Sets](./06-sets.md) · **Next:** [08 — Operators](./08-operators.md)

## Difficulty Level

- **Beginner**

## 1. Basic Definition

A **dictionary** (`dict`) is a mutable mapping of unique, hashable keys to values, backed by a hash table providing O(1) average access. Since Python 3.7, dicts preserve insertion order.

## 2. Simple Explanation

A dict is like a **real dictionary or phone book** — you look up a word (key) to get its definition (value). Instead of positions, you use meaningful keys.

## 3. Why It Is Used

- To associate data (username → profile, product → price).
- Fast lookups by key instead of scanning a list.
- To model structured data (like JSON).

## 4. Key Points

- Keys must be unique and hashable; values can be anything.
- Insertion-ordered (3.7+).
- Access: `d[key]` (raises `KeyError`) or `d.get(key, default)` (safe).
- Methods: `keys()`, `values()`, `items()`, `get()`, `setdefault()`, `pop()`, `update()`.
- Dict comprehensions: `{k: v for ...}`.

## 5. Syntax

```python
d = {"name": "Sam", "age": 30}
d["email"] = "sam@x.com"     # add/update
val = d.get("age", 0)        # safe access
for k, v in d.items():
    print(k, v)
```

## 6. Example

```python
prices = {"apple": 50, "banana": 20}
prices["cherry"] = 80
print(prices.get("mango", "not found"))  # not found

# Count word frequency
text = "a b a c b a".split()
counts = {}
for word in text:
    counts[word] = counts.get(word, 0) + 1
print(counts)   # {'a': 3, 'b': 2, 'c': 1}
```

## 7. Real World Use Case

- Representing a JSON API response.
- Caching computed results (memoization).
- Counting occurrences / grouping data.
- Configuration settings.

## 8. Interview Questions

1. **Q:** Are dicts ordered? **A:** Yes, insertion-ordered since Python 3.7.
2. **Q:** `d[key]` vs `d.get(key)`? **A:** `[]` raises `KeyError` if absent; `get` returns `None`/default.
3. **Q:** What can be a dict key? **A:** Any hashable (immutable-ish) object — `str`, `int`, `tuple`.
4. **Q:** How to merge two dicts? **A:** `{**a, **b}` or `a | b` (3.9+) or `a.update(b)`.
5. **Q:** What is `setdefault`? **A:** Returns the value for a key, inserting a default if absent.

## 9. Common Mistakes

- Using `d[key]` for possibly-missing keys → `KeyError`.
- Using a mutable object (list) as a key.
- Modifying a dict while iterating its keys.
- Assuming `.keys()` returns a list (it's a view).

## 10. Advanced Notes

- `collections.defaultdict` auto-creates default values; `Counter` counts; `OrderedDict` for explicit ordering semantics.
- Dict views (`keys`, `values`, `items`) are dynamic and reflect changes.
- Hashing custom objects requires defining `__hash__` and `__eq__`.
- Dicts are central to Python internals (namespaces, `__dict__`).

---

**Topic 07 of 21** in [Python Basics](./README.md) · Follow topics in order.

[← 06 — Sets](./06-sets.md) · [📚 All topics](./README.md) · [08 — Operators →](./08-operators.md)

[⬅️ Back to Python Basics](./README.md)
