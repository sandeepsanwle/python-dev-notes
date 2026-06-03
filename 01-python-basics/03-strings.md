# 03 — Strings

> Immutable sequences of Unicode characters.

> **Learning path:** Topic **3 of 21** · **Previous:** [02 — Data Types](./02-data-types.md) · **Next:** [04 — Lists](./04-lists.md)

## Difficulty Level

- **Beginner**

## 1. Basic Definition

A **string** is an immutable, ordered sequence of Unicode characters represented by the `str` type. Once created, a string cannot be modified in place.

## 2. Simple Explanation

A string is just **text** — a word, a sentence, or any characters wrapped in quotes. Because strings are immutable, "editing" one actually creates a brand-new string.

## 3. Why It Is Used

- To store and manipulate text: names, messages, file paths, JSON.
- To format output for users and logs.
- To process input from files, forms, and APIs.

## 4. Key Points

- Immutable — methods return new strings.
- Support indexing and slicing: `s[0]`, `s[1:4]`, `s[::-1]`.
- f-strings (`f"{var}"`) are the modern formatting method.
- Common methods: `.strip()`, `.split()`, `.join()`, `.replace()`, `.lower()`, `.upper()`, `.find()`, `.startswith()`.
- Use triple quotes for multi-line strings.

## 5. Syntax

```python
s = "hello"
s2 = 'world'
multi = """line1
line2"""
formatted = f"{s} {s2}"   # f-string
```

## 6. Example

```python
name = "  python DEV  "
clean = name.strip().title()
print(clean)                 # Python Dev

csv = "a,b,c"
print(csv.split(","))        # ['a', 'b', 'c']
print("-".join(["2024","01","15"]))  # 2024-01-15
print("racecar"[::-1])       # racecar (reversed)
print(f"Length is {len(clean)}")
```

## 7. Real World Use Case

- Cleaning and normalizing user input before saving to a database.
- Building dynamic SQL/log messages (prefer parameterized queries for SQL!).
- Parsing log lines and CSV rows.

## 8. Interview Questions

1. **Q:** Are strings mutable? **A:** No, they are immutable.
2. **Q:** Difference between `find()` and `index()`? **A:** `find()` returns `-1` if not found; `index()` raises `ValueError`.
3. **Q:** How to reverse a string? **A:** `s[::-1]`.
4. **Q:** What's the most efficient way to build a string in a loop? **A:** Collect parts in a list and `"".join(list)` — avoids quadratic concatenation.
5. **Q:** f-string vs `.format()` vs `%`? **A:** f-strings are fastest and most readable (Python 3.6+).

## 9. Common Mistakes

- Trying to modify a string by index (`s[0] = "H"`) → `TypeError`.
- Building strings with `+=` in large loops (slow). Use `join`.
- Forgetting `strip()` on user input.
- Mixing up `split()` (string → list) and `join()` (list → string).

## 10. Advanced Notes

- Strings are interned for performance; identical literals may share memory.
- Use `str.translate()` with `str.maketrans()` for fast character mapping.
- `bytes` vs `str`: encode/decode with `.encode("utf-8")` / `.decode("utf-8")`.
- f-strings support format specs: `f"{value:.2f}"`, `f"{n:>10}"`, `f"{x:,}"`.

---

**Topic 03 of 21** in [Python Basics](./README.md) · Follow topics in order.

[← 02 — Data Types](./02-data-types.md) · [📚 All topics](./README.md) · [04 — Lists →](./04-lists.md)

[⬅️ Back to Python Basics](./README.md)
