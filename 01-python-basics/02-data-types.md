# 02 — Data Types

> The kinds of values Python can store and operate on.

> **Learning path:** Topic **2 of 21** · **Previous:** [01 — Variables](./01-variables.md) · **Next:** [03 — Strings](./03-strings.md)

## Difficulty Level

- **Beginner**

## 1. Basic Definition

A **data type** classifies a value, determining the operations that can be performed on it and how it is stored in memory. Python has built-in types like `int`, `float`, `str`, `bool`, `list`, `tuple`, `set`, and `dict`.

## 2. Simple Explanation

Just like in real life you have different containers for different things (a bottle for water, a box for books), Python uses different data types for different kinds of values — numbers, text, true/false, and collections.

## 3. Why It Is Used

- To represent real-world data correctly (age as a number, name as text).
- To enable type-appropriate operations (math on numbers, slicing on strings).
- To choose efficient storage for the task.

## 4. Key Points

- **Numeric:** `int`, `float`, `complex`.
- **Text:** `str`.
- **Boolean:** `bool` (`True`/`False`, subclass of `int`).
- **Sequence:** `list`, `tuple`, `range`.
- **Set:** `set`, `frozenset`.
- **Mapping:** `dict`.
- **None:** `NoneType` — represents "no value".
- **Mutable** (changeable): `list`, `dict`, `set`. **Immutable**: `int`, `float`, `str`, `tuple`, `frozenset`.

## 5. Syntax

```python
x = 10            # int
y = 3.14          # float
name = "Python"   # str
flag = True       # bool
items = [1, 2]    # list
point = (1, 2)    # tuple
unique = {1, 2}   # set
person = {"a": 1} # dict
nothing = None    # NoneType

print(type(x))    # <class 'int'>
```

## 6. Example

```python
data = 42
print(type(data))            # <class 'int'>

# Type conversion (casting)
price = "19.99"
print(float(price) + 1)      # 20.99
print(int(3.9))              # 3 (truncates)
print(str(100) + " items")   # 100 items
print(bool(0), bool(""))     # False False
```

## 7. Real World Use Case

- Parsing a CSV: numbers come in as strings and must be cast to `int`/`float`.
- Form validation: ensuring an "age" field is an integer.
- Using a `dict` to model a JSON API response.

## 8. Interview Questions

1. **Q:** Mutable vs immutable types? **A:** Mutable can change in place (`list`, `dict`, `set`); immutable cannot (`int`, `str`, `tuple`).
2. **Q:** Is `bool` a separate type? **A:** It's a subclass of `int`; `True == 1` and `False == 0`.
3. **Q:** How do you check a variable's type? **A:** `type(x)` or `isinstance(x, int)`.
4. **Q:** What does `int("3.5")` do? **A:** Raises `ValueError`; use `int(float("3.5"))`.
5. **Q:** Why prefer `isinstance` over `type`? **A:** It respects inheritance and accepts multiple types.

## 9. Common Mistakes

- Concatenating `str` and `int` directly → `TypeError`.
- Expecting `int()` to round (it truncates).
- Comparing types with `type(x) == int` instead of `isinstance`.
- Mutating a default mutable argument (more in Functions).

## 10. Advanced Notes

- `float` follows IEEE 754; `0.1 + 0.2 != 0.3`. Use `decimal.Decimal` or `math.isclose`.
- `complex` numbers: `3 + 4j`.
- `int` has arbitrary precision (no overflow).
- Use `sys.getsizeof()` to inspect memory footprint.

---

**Topic 02 of 21** in [Python Basics](./README.md) · Follow topics in order.

[← 01 — Variables](./01-variables.md) · [📚 All topics](./README.md) · [03 — Strings →](./03-strings.md)

[⬅️ Back to Python Basics](./README.md)
