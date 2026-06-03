# 01 — Variables

> Named references that point to values stored in memory.

> **Learning path:** Topic **1 of 21** · **Previous:** None (start here) · **Next:** [02 — Data Types](./02-data-types.md)

## Difficulty Level

- **Beginner**

## 1. Basic Definition

A **variable** is a symbolic name bound to an object in memory. In Python, variables are references (labels) to objects rather than fixed memory boxes — assignment binds a name to an object.

## 2. Simple Explanation

Think of a variable as a **name tag** you stick on a value. Instead of remembering "the number 25", you label it `age = 25` and use `age` everywhere. If you point the tag to something else, the old value may be left behind (and cleaned up automatically).

## 3. Why It Is Used

- To store and reuse data without repeating literal values.
- To make code readable (`total_price` is clearer than `42.99`).
- To hold intermediate results in computations.

## 4. Key Points

- Python is **dynamically typed** — you don't declare a type; it's inferred.
- Variables are **references to objects**, not containers.
- Naming rules: start with a letter or `_`, no spaces, case-sensitive.
- Convention: `snake_case` for variables, `UPPER_CASE` for constants.
- Multiple assignment: `a, b = 1, 2`.

## 5. Syntax

```python
variable_name = value
x, y, z = 1, 2, 3        # multiple assignment
a = b = c = 0            # chained assignment
```

## 6. Example

```python
name = "Aisha"
age = 28
height = 5.6
is_developer = True

print(f"{name} is {age} years old.")  # Aisha is 28 years old.

# Swapping without a temp variable
a, b = 10, 20
a, b = b, a
print(a, b)  # 20 10
```

## 7. Real World Use Case

- Storing a user's session ID after login.
- Holding a running total in a shopping cart calculation.
- Keeping configuration values like `MAX_RETRIES = 3`.

## 8. Interview Questions

1. **Q:** Are Python variables typed? **A:** The variable name itself is untyped; the *object* it points to has a type. Python is dynamically typed.
2. **Q:** What does `a = b = []` do? **A:** Both `a` and `b` reference the **same** list object; mutating one affects the other.
3. **Q:** How do you swap two variables without a temp? **A:** `a, b = b, a`.
4. **Q:** What's the difference between `is` and `==`? **A:** `==` compares values; `is` compares identity (same object in memory).
5. **Q:** What happens to an object with no references? **A:** It becomes eligible for garbage collection.

## 9. Common Mistakes

- Using a variable before assigning it → `NameError`.
- Assuming `a = b` copies a mutable object (it shares the reference).
- Using reserved keywords (`class`, `def`) as names.
- Confusing `=` (assignment) with `==` (comparison).

## 10. Advanced Notes

- Small integers (`-5` to `256`) and short strings are **cached/interned** by CPython, so `is` may return `True` unexpectedly.
- Names live in namespaces (dictionaries); `globals()` and `locals()` expose them.
- Use `id(var)` to inspect an object's identity (memory address in CPython).

---

**Topic 01 of 21** in [Python Basics](./README.md) · Follow topics in order.

[📚 All topics](./README.md) · [02 — Data Types →](./02-data-types.md)

[⬅️ Back to Python Basics](./README.md)
