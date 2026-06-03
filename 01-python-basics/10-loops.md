# 10 — Loops

> Repeat a block of code multiple times.

> **Learning path:** Topic **10 of 21** · **Previous:** [09 — Conditions](./09-conditions.md) · **Next:** [11 — Functions](./11-functions.md)

## Difficulty Level

- **Beginner**

## 1. Basic Definition

**Loops** are control structures that repeatedly execute a block of code. Python provides `for` (iterate over an iterable) and `while` (repeat while a condition holds).

## 2. Simple Explanation

A loop is **"do this again and again"** until you're done — like washing each plate in a stack until none remain.

## 3. Why It Is Used

- To process every item in a collection.
- To repeat an action until a condition changes.
- To automate repetitive tasks.

## 4. Key Points

- `for x in iterable:` iterates items directly.
- `while condition:` repeats while true.
- `break` exits the loop; `continue` skips to the next iteration.
- `for...else` runs `else` if the loop wasn't broken.
- Use `range()` for numeric loops; `enumerate()` for index+value; `zip()` for parallel iteration.

## 5. Syntax

```python
for item in iterable:
    ...

while condition:
    ...

for i, val in enumerate(seq):
    ...
```

## 6. Example

```python
for i in range(1, 4):
    print(i)             # 1 2 3

fruits = ["apple", "banana"]
for idx, fruit in enumerate(fruits, start=1):
    print(idx, fruit)    # 1 apple / 2 banana

n = 5
while n > 0:
    print(n)
    n -= 1

for x in range(10):
    if x == 3:
        break
    print(x)             # 0 1 2
```

## 7. Real World Use Case

- Iterating over database rows to render a report.
- Polling an API until a job completes (`while`).
- Processing each line of a large log file.

## 8. Interview Questions

1. **Q:** `for` vs `while`? **A:** `for` iterates a known iterable; `while` repeats until a condition becomes false.
2. **Q:** What does `for...else` do? **A:** The `else` runs only if the loop completed without `break`.
3. **Q:** `break` vs `continue`? **A:** `break` exits the loop; `continue` skips to the next iteration.
4. **Q:** How to loop with index? **A:** `enumerate(iterable)`.
5. **Q:** How to iterate two lists together? **A:** `zip(a, b)`.

## 9. Common Mistakes

- Infinite `while` loops (forgetting to update the condition).
- Modifying a list while iterating it.
- Using `range(len(x))` instead of `enumerate(x)`.
- Off-by-one errors with `range` bounds.

## 10. Advanced Notes

- Prefer iterating directly over containers; it's faster and clearer.
- `itertools` provides powerful loop tools: `chain`, `product`, `combinations`, `islice`.
- Generators let you loop lazily over huge/infinite sequences.
- Loop overhead can be reduced via comprehensions or vectorized libraries (NumPy).

---

**Topic 10 of 21** in [Python Basics](./README.md) · Follow topics in order.

[← 09 — Conditions](./09-conditions.md) · [📚 All topics](./README.md) · [11 — Functions →](./11-functions.md)

[⬅️ Back to Python Basics](./README.md)
