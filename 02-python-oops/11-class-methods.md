# 11 — Class Methods

> Methods bound to the class, receiving `cls`.

> **Learning path:** Topic **11 of 12** · **Previous:** [10 — Static Methods](./10-static-methods.md) · **Next:** [12 — SOLID Principles](./12-solid-principles.md)

## Difficulty Level

- **Intermediate**

## 1. Basic Definition

A **class method** is a method bound to the class rather than an instance; it receives the class itself as its first argument (`cls`) and is declared with `@classmethod`. Commonly used for factory methods.

## 2. Simple Explanation

A class method **works with the class as a whole** rather than one object. It's perfect for "alternative constructors" that build instances in different ways.

## 3. Why It Is Used

- To create alternative constructors (factory methods).
- To access/modify class-level state.
- To support inheritance-aware behavior (`cls` respects subclasses).

## 4. Key Points

- Declared with `@classmethod`; first param is `cls`.
- `cls` refers to the actual class (subclass-aware).
- Common pattern: `from_x` factory methods.
- Can read/modify class attributes.
- Callable via class or instance.

## 5. Syntax

```python
class C:
    count = 0
    @classmethod
    def create(cls, *args):
        cls.count += 1
        return cls(*args)
```

## 6. Example

```python
class Date:
    def __init__(self, year, month, day):
        self.year, self.month, self.day = year, month, day

    @classmethod
    def from_string(cls, text):          # alternative constructor
        y, m, d = map(int, text.split("-"))
        return cls(y, m, d)

    def __repr__(self):
        return f"Date({self.year}, {self.month}, {self.day})"

d = Date.from_string("2024-01-15")
print(d)        # Date(2024, 1, 15)
```

## 7. Real World Use Case

- `dict.fromkeys()`, `datetime.fromtimestamp()` style factories.
- ORM methods like `Model.objects.create()`.
- Counting/registering instances at the class level.

## 8. Interview Questions

1. **Q:** What is a class method? **A:** A method receiving `cls`, bound to the class.
2. **Q:** Why use class methods? **A:** For factory methods and class-level state.
3. **Q:** `cls` vs `self`? **A:** `cls` is the class; `self` is the instance.
4. **Q:** Why is `cls` subclass-aware? **A:** It refers to the actual calling class, so factories return the right subtype.
5. **Q:** Class method vs static method? **A:** Class methods get `cls`; static methods get nothing.

## 9. Common Mistakes

- Using `self` instead of `cls`.
- Hardcoding the class name instead of using `cls` (breaks inheritance).
- Confusing when to use class vs static methods.
- Mutating shared class state unexpectedly.

## 10. Advanced Notes

- `cls(...)` in factories respects subclasses (returns the right type).
- Class methods combine with `@property` via `classproperty` recipes (3.9–3.10 only natively).
- Useful for registries and singleton patterns.
- Inheritance interacts with class-level mutable state—be careful.

---

**Topic 11 of 12** in [Python OOP](./README.md) · Follow topics in order.

[← 10 — Static Methods](./10-static-methods.md) · [📚 All topics](./README.md) · [12 — SOLID Principles →](./12-solid-principles.md)

[⬅️ Back to Python OOP](./README.md)
