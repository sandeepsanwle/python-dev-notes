# 18 — List Comprehension

> Concise syntax for building lists.

> **Learning path:** Topic **18 of 21** · **Previous:** [17 — Exception Handling](./17-exception-handling.md) · **Next:** [19 — Lambda Functions](./19-lambda-functions.md)

## Difficulty Level

- **Beginner**

## 1. Basic Definition

A **list comprehension** is a concise, readable syntax for creating a new list by applying an expression to each item of an iterable, optionally filtering with a condition.

## 2. Simple Explanation

It's a **one-line loop that builds a list**. Instead of writing a `for` loop with `.append()`, you describe the result directly.

## 3. Why It Is Used

- To write cleaner, more readable transformations.
- Often faster than equivalent `for` loops.
- To filter and map data in one expression.

## 4. Key Points

- Syntax: `[expr for item in iterable if condition]`.
- Supports nesting and multiple `for`/`if` clauses.
- Variants: set `{ }`, dict `{k: v}`, generator `( )`.
- Keep them readable — avoid deeply nested comprehensions.
- Comprehension variables don't leak into the outer scope.

## 5. Syntax

```python
[expression for item in iterable if condition]
{k: v for item in iterable}        # dict comprehension
{expr for item in iterable}        # set comprehension
(expr for item in iterable)        # generator expression
```

## 6. Example

```python
nums = [1, 2, 3, 4, 5, 6]

squares = [n * n for n in nums]
print(squares)                  # [1,4,9,16,25,36]

evens = [n for n in nums if n % 2 == 0]
print(evens)                    # [2,4,6]

pairs = [(x, y) for x in [1, 2] for y in [3, 4]]
print(pairs)                    # [(1,3),(1,4),(2,3),(2,4)]

squared_map = {n: n*n for n in nums}
```

## 7. Real World Use Case

- Extracting a field from a list of dicts: `[u["name"] for u in users]`.
- Filtering rows that match a condition.
- Building lookup dicts from records.

## 8. Interview Questions

1. **Q:** Comprehension vs loop performance? **A:** Comprehensions are typically faster (optimized bytecode, no repeated `.append`).
2. **Q:** How to add a condition? **A:** `[x for x in it if cond]`; for if/else use `[a if c else b for x in it]`.
3. **Q:** Generator expression vs list comprehension? **A:** `()` is lazy and memory-efficient; `[]` builds the whole list.
4. **Q:** Do comprehension variables leak? **A:** No, they have their own scope in Python 3.
5. **Q:** When NOT to use one? **A:** When logic is complex or has side effects — a normal loop is clearer.

## 9. Common Mistakes

- Cramming too much logic into one line (unreadable).
- Confusing the position of `if` (filter) vs `if/else` (expression).
- Using a comprehension purely for side effects (use a loop).
- Building a giant list when a generator would do.

## 10. Advanced Notes

- Nested comprehensions read outer-to-inner left-to-right.
- Generator expressions integrate with `sum`, `any`, `all`, `max`.
- Walrus operator can be used inside comprehensions (3.8+).
- Comprehensions create a separate function scope under the hood.

---

**Topic 18 of 21** in [Python Basics](./README.md) · Follow topics in order.

[← 17 — Exception Handling](./17-exception-handling.md) · [📚 All topics](./README.md) · [19 — Lambda Functions →](./19-lambda-functions.md)

[⬅️ Back to Python Basics](./README.md)
