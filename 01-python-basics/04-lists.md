# 04 — Lists

> Ordered, mutable collections of items.

> **Learning path:** Topic **4 of 21** · **Previous:** [03 — Strings](./03-strings.md) · **Next:** [05 — Tuples](./05-tuples.md)

## Difficulty Level

- **Beginner**

## 1. Basic Definition

A **list** is an ordered, mutable sequence that can hold heterogeneous objects, accessed by zero-based index. Implemented as a dynamic array in CPython.

## 2. Simple Explanation

A list is like a **shopping list** — items in order that you can add to, remove from, or reorder anytime. Each item has a position number starting at 0.

## 3. Why It Is Used

- To store collections of related items (users, scores, rows).
- When order matters and you need to add/remove items.
- As the default general-purpose container in Python.

## 4. Key Points

- Mutable, ordered, allows duplicates.
- Indexing/slicing: `lst[0]`, `lst[-1]`, `lst[1:3]`.
- Common methods: `append`, `extend`, `insert`, `pop`, `remove`, `sort`, `reverse`, `index`, `count`.
- `append` adds one item; `extend` adds many.
- Lists can be nested (`[[1,2],[3,4]]`).

## 5. Syntax

```python
items = [1, 2, 3]
items.append(4)          # [1,2,3,4]
items.insert(0, 0)       # [0,1,2,3,4]
items[1:3]               # slicing
```

## 6. Example

```python
nums = [5, 2, 9, 1]
nums.append(7)
nums.sort()
print(nums)               # [1, 2, 5, 7, 9]
print(nums[-1])           # 9 (last)
print(nums[1:3])          # [2, 5]

doubled = [n * 2 for n in nums]   # list comprehension
print(doubled)            # [2, 4, 10, 14, 18]
```

## 7. Real World Use Case

- Holding rows fetched from a database query.
- A task queue you process in order.
- Collecting validation errors before returning them.

## 8. Interview Questions

1. **Q:** List vs tuple? **A:** Lists are mutable; tuples are immutable and hashable.
2. **Q:** `append` vs `extend`? **A:** `append` adds the argument as a single element; `extend` iterates and adds each element.
3. **Q:** How to copy a list? **A:** `lst.copy()`, `lst[:]`, or `list(lst)` (shallow); `copy.deepcopy` for nested.
4. **Q:** Time complexity of `append` vs `insert(0, x)`? **A:** `append` is O(1) amortized; `insert(0, x)` is O(n).
5. **Q:** How to remove duplicates preserving order? **A:** `list(dict.fromkeys(lst))`.

## 9. Common Mistakes

- Modifying a list while iterating over it → skipped elements/bugs.
- `b = a` then mutating `b` also changes `a` (shared reference).
- Using `list * n` with nested lists creates shared inner references.
- Default mutable argument `def f(x=[])` — shared across calls.

## 10. Advanced Notes

- Lists are dynamic arrays; over-allocate to make `append` amortized O(1).
- `sort()` is stable (Timsort) and in-place; `sorted()` returns a new list.
- For frequent pops from both ends, use `collections.deque` (O(1)).
- Slicing creates a shallow copy.

---

**Topic 04 of 21** in [Python Basics](./README.md) · Follow topics in order.

[← 03 — Strings](./03-strings.md) · [📚 All topics](./README.md) · [05 — Tuples →](./05-tuples.md)

[⬅️ Back to Python Basics](./README.md)
