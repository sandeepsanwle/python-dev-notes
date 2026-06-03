# 09 — Conditions

> Control program flow based on boolean logic.

> **Learning path:** Topic **9 of 21** · **Previous:** [08 — Operators](./08-operators.md) · **Next:** [10 — Loops](./10-loops.md)

## Difficulty Level

- **Beginner**

## 1. Basic Definition

**Conditional statements** (`if`, `elif`, `else`) execute blocks of code selectively based on whether expressions evaluate to `True` or `False`.

## 2. Simple Explanation

Conditions are **decisions**: "IF it's raining, take an umbrella, ELSE wear sunglasses." The program picks a path based on what's true.

## 3. Why It Is Used

- To make programs respond differently to different inputs.
- To validate data and handle edge cases.
- To branch logic (login success vs failure).

## 4. Key Points

- Syntax uses a colon and indentation (no braces).
- `elif` chains multiple conditions; only the first true branch runs.
- Truthiness: `0`, `""`, `[]`, `{}`, `None` are falsy; most else is truthy.
- Ternary expression: `a if cond else b`.
- `match`/`case` (3.10+) for structural pattern matching.

## 5. Syntax

```python
if condition:
    ...
elif other_condition:
    ...
else:
    ...

value = "yes" if x > 0 else "no"   # ternary
```

## 6. Example

```python
score = 76

if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"
elif score >= 60:
    grade = "C"
else:
    grade = "F"

print(grade)        # B

# Truthiness
items = []
if not items:
    print("Empty list!")
```

## 7. Real World Use Case

- Routing a request based on HTTP method.
- Applying discounts based on cart total.
- Access control: admin vs regular user.

## 8. Interview Questions

1. **Q:** What values are falsy in Python? **A:** `0`, `0.0`, `""`, `[]`, `{}`, `()`, `set()`, `None`, `False`.
2. **Q:** Ternary syntax? **A:** `value_if_true if condition else value_if_false`.
3. **Q:** Difference between `elif` and nested `if`? **A:** `elif` is mutually exclusive and flatter/cleaner.
4. **Q:** What is short-circuit evaluation? **A:** `and`/`or` stop evaluating once the result is determined.
5. **Q:** When to use `match`/`case`? **A:** For clean structural matching of shapes/patterns (3.10+).

## 9. Common Mistakes

- Using `=` instead of `==` in a condition.
- Incorrect indentation → `IndentationError` or wrong branch.
- Redundant `if x == True:` instead of `if x:`.
- Forgetting that non-empty containers are truthy.

## 10. Advanced Notes

- Combine conditions with `and`/`or`; leverage short-circuiting to guard expensive calls.
- `match`/`case` supports capture, guards, and destructuring.
- Avoid deep nesting — use early returns (guard clauses).
- Conditional expressions can be chained but become unreadable quickly.

---

**Topic 09 of 21** in [Python Basics](./README.md) · Follow topics in order.

[← 08 — Operators](./08-operators.md) · [📚 All topics](./README.md) · [10 — Loops →](./10-loops.md)

[⬅️ Back to Python Basics](./README.md)
