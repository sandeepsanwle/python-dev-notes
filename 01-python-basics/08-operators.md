# 08 — Operators

> Symbols that perform operations on values.

> **Learning path:** Topic **8 of 21** · **Previous:** [07 — Dictionaries](./07-dictionaries.md) · **Next:** [09 — Conditions](./09-conditions.md)

## Difficulty Level

- **Beginner**

## 1. Basic Definition

**Operators** are special symbols or keywords that perform computations on operands — arithmetic, comparison, logical, assignment, bitwise, membership, and identity operations.

## 2. Simple Explanation

Operators are the **action symbols** of code — `+` adds, `>` compares, `and` combines conditions. They take values and produce a result.

## 3. Why It Is Used

- To do math, compare values, and combine boolean conditions.
- To check membership and identity.
- To manipulate bits for low-level tasks.

## 4. Key Points

| Category | Operators |
| --- | --- |
| Arithmetic | `+ - * / // % **` |
| Comparison | `== != > < >= <=` |
| Logical | `and or not` |
| Assignment | `= += -= *= /= //= **=` |
| Bitwise | `& \| ^ ~ << >>` |
| Membership | `in`, `not in` |
| Identity | `is`, `is not` |

- `/` is float division; `//` is floor division.
- `and`/`or` are **short-circuit** and return operands, not just booleans.

## 5. Syntax

```python
a + b        # arithmetic
a == b       # comparison
a and b      # logical
x in lst     # membership
x is None    # identity
```

## 6. Example

```python
print(7 / 2)     # 3.5
print(7 // 2)    # 3  (floor)
print(7 % 2)     # 1  (remainder)
print(2 ** 10)   # 1024

print(5 > 3 and 2 < 4)   # True
print("a" in "cat")       # True
print(None is None)       # True

x = 10
x += 5
print(x)         # 15
```

## 7. Real World Use Case

- `%` to check even/odd or wrap around indices.
- `in` to validate a value against allowed options.
- Bitwise flags for permission systems.

## 8. Interview Questions

1. **Q:** `/` vs `//`? **A:** `/` returns float; `//` floors to nearest lower integer.
2. **Q:** `==` vs `is`? **A:** `==` compares values; `is` compares object identity.
3. **Q:** What does `and` return? **A:** The first falsy operand or the last operand (short-circuit), not necessarily a bool.
4. **Q:** Result of `5 % -3`? **A:** `-1` — sign follows the divisor in Python.
5. **Q:** What is operator precedence for `2 + 3 * 4`? **A:** `*` before `+` → `14`.

## 9. Common Mistakes

- Using `is` to compare values (`x is 5`) — works only by coincidence for cached ints.
- Confusing `=` with `==`.
- Forgetting `//` floors toward negative infinity (`-7 // 2 == -4`).
- Chaining comparisons incorrectly (Python supports `1 < x < 10`).

## 10. Advanced Notes

- Operators map to dunder methods: `+` → `__add__`, `<` → `__lt__`. Override them for custom classes.
- The walrus operator `:=` assigns within expressions (3.8+).
- Chained comparisons (`a < b < c`) evaluate `b` once.
- Bitwise operators are key in flags, hashing, and performance code.

---

**Topic 08 of 21** in [Python Basics](./README.md) · Follow topics in order.

[← 07 — Dictionaries](./07-dictionaries.md) · [📚 All topics](./README.md) · [09 — Conditions →](./09-conditions.md)

[⬅️ Back to Python Basics](./README.md)
