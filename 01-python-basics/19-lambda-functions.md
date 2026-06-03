# 19 — Lambda Functions

> Small anonymous functions in one line.

> **Learning path:** Topic **19 of 21** · **Previous:** [18 — List Comprehension](./18-list-comprehension.md) · **Next:** [20 — Iterators](./20-iterators.md)

## Difficulty Level

- **Beginner**

## 1. Basic Definition

A **lambda function** is a small, anonymous function defined with the `lambda` keyword, consisting of a single expression whose value is returned.

## 2. Simple Explanation

A lambda is a **throwaway mini-function** with no name, perfect for quick, one-line operations you don't want to formally define with `def`.

## 3. Why It Is Used

- As short callbacks for `sorted`, `map`, `filter`, `key=`.
- To avoid cluttering code with tiny named functions.
- For inline behavior passed to higher-order functions.

## 4. Key Points

- Syntax: `lambda args: expression`.
- Can take multiple arguments; body is a single expression (no statements).
- Implicitly returns the expression's value.
- Often used with `key=` in sorting.
- Prefer `def` for anything non-trivial.

## 5. Syntax

```python
lambda parameters: expression
square = lambda x: x * x
add = lambda a, b: a + b
```

## 6. Example

```python
square = lambda x: x * x
print(square(5))                 # 25

people = [("Sam", 30), ("Ana", 25), ("Lee", 35)]
people.sort(key=lambda p: p[1])  # sort by age
print(people)                    # [('Ana',25),('Sam',30),('Lee',35)]

nums = [1, 2, 3, 4]
print(list(map(lambda x: x * 2, nums)))      # [2,4,6,8]
print(list(filter(lambda x: x % 2 == 0, nums)))  # [2,4]
```

## 7. Real World Use Case

- Sorting records by a specific field.
- Defining a key extractor for `max`/`min`.
- Quick transformations in data pipelines.

## 8. Interview Questions

1. **Q:** Lambda vs `def`? **A:** Lambda is anonymous and limited to one expression; `def` supports statements and a name.
2. **Q:** Can a lambda have multiple statements? **A:** No — only a single expression.
3. **Q:** Common use of lambda? **A:** As the `key` argument in `sorted`/`max`/`min`.
4. **Q:** Does a lambda return a value? **A:** Yes, the expression's result implicitly.
5. **Q:** Why might PEP 8 discourage assigning lambdas to names? **A:** Use `def` for named functions — clearer and gives a proper name in tracebacks.

## 9. Common Mistakes

- Writing complex logic in a lambda (use `def`).
- Late-binding closures in loops capturing the same variable.
- Assigning a lambda to a name unnecessarily.
- Expecting statements (assignments, loops) inside a lambda.

## 10. Advanced Notes

- Lambdas are full function objects (`types.FunctionType`).
- Combine with `functools.reduce` for folds.
- List comprehensions often replace `map`/`filter` + lambda more readably.
- Default arguments can capture loop variables to avoid late binding: `lambda x=i: x`.

---

**Topic 19 of 21** in [Python Basics](./README.md) · Follow topics in order.

[← 18 — List Comprehension](./18-list-comprehension.md) · [📚 All topics](./README.md) · [20 — Iterators →](./20-iterators.md)

[⬅️ Back to Python Basics](./README.md)
