# 05 — Tuples

> Ordered, immutable collections.

> **Learning path:** Topic **5 of 21** · **Previous:** [04 — Lists](./04-lists.md) · **Next:** [06 — Sets](./06-sets.md)

## Difficulty Level

- **Beginner**

## 1. Basic Definition

A **tuple** is an ordered, immutable sequence. Once created, its contents cannot be changed, making it hashable (usable as dict keys / set members) if its elements are hashable.

## 2. Simple Explanation

A tuple is like a **sealed package** of items in order — you can look inside but you can't add, remove, or change what's in it.

## 3. Why It Is Used

- To represent fixed collections (coordinates `(x, y)`, RGB colors).
- To return multiple values from a function.
- As dictionary keys or set elements (needs immutability).
- To protect data from accidental modification.

## 4. Key Points

- Immutable, ordered, allows duplicates.
- Defined with parentheses (optional): `(1, 2)` or `1, 2`.
- Single-element tuple needs a trailing comma: `(1,)`.
- Supports unpacking: `x, y = point`.
- Slightly faster and more memory-efficient than lists.

## 5. Syntax

```python
point = (3, 4)
single = (42,)          # comma is required
also_tuple = 1, 2, 3    # parentheses optional
x, y = point            # unpacking
```

## 6. Example

```python
def min_max(nums):
    return min(nums), max(nums)   # returns a tuple

lo, hi = min_max([4, 1, 8, 3])
print(lo, hi)            # 1 8

rgb = (255, 128, 0)
print(rgb[0])            # 255

# Tuple as dict key
locations = {(0, 0): "origin", (1, 2): "point A"}
print(locations[(0, 0)]) # origin
```

## 7. Real World Use Case

- Returning `(status_code, body)` from a function.
- Database rows returned as tuples.
- Coordinates, dates, and other fixed records.

## 8. Interview Questions

1. **Q:** Why use a tuple over a list? **A:** Immutability (safety), hashability, slight performance/memory gains.
2. **Q:** Can a tuple contain mutable objects? **A:** Yes — `([1,2], 3)`; but then the tuple is not hashable.
3. **Q:** How to create a one-element tuple? **A:** `(x,)` with a trailing comma.
4. **Q:** What is tuple unpacking? **A:** Assigning tuple elements to multiple variables: `a, b = (1, 2)`.
5. **Q:** Are tuples always faster than lists? **A:** Marginally for creation/iteration; not a reason to choose blindly.

## 9. Common Mistakes

- Forgetting the trailing comma for a single-element tuple.
- Trying to modify a tuple → `TypeError`.
- Assuming a tuple is hashable when it contains a list.
- Confusing unpacking arity (`a, b = (1, 2, 3)` → error).

## 10. Advanced Notes

- `collections.namedtuple` adds field names for readability.
- Extended unpacking: `a, *rest = (1, 2, 3, 4)`.
- Tuples are used internally for multiple return values and `*args`.
- A tuple's immutability is shallow — referenced mutable objects can still change.

---

**Topic 05 of 21** in [Python Basics](./README.md) · Follow topics in order.

[← 04 — Lists](./04-lists.md) · [📚 All topics](./README.md) · [06 — Sets →](./06-sets.md)

[⬅️ Back to Python Basics](./README.md)
