# 10 — Static Methods

> Methods that don't access instance or class state.

> **Learning path:** Topic **10 of 12** · **Previous:** [09 — Method Overloading](./09-method-overloading.md) · **Next:** [11 — Class Methods](./11-class-methods.md)

## Difficulty Level

- **Intermediate**

## 1. Basic Definition

A **static method** is a method bound to a class rather than an instance, receiving neither `self` nor `cls`. It behaves like a regular function namespaced within the class, declared with `@staticmethod`.

## 2. Simple Explanation

A static method is a **utility function that lives inside a class** for organization. It doesn't need the object or the class — it just does a related job.

## 3. Why It Is Used

- To group utility functions logically with a class.
- When behavior relates to the class but needs no instance/class data.
- For helper/validation functions.

## 4. Key Points

- Declared with `@staticmethod`.
- Takes no `self`/`cls`.
- Callable via class or instance.
- Cannot access or modify instance/class state.
- Pure organization — no implicit first argument.

## 5. Syntax

```python
class C:
    @staticmethod
    def helper(x, y):
        return x + y
```

## 6. Example

```python
class MathUtils:
    @staticmethod
    def is_even(n):
        return n % 2 == 0

    @staticmethod
    def add(a, b):
        return a + b

print(MathUtils.is_even(4))   # True
print(MathUtils.add(2, 3))    # 5
# Works on instances too
print(MathUtils().is_even(7)) # False
```

## 7. Real World Use Case

- Validation helpers (`User.is_valid_email(s)`).
- Math/format utilities grouped with a class.
- Conversion functions related to a type.

## 8. Interview Questions

1. **Q:** What is a static method? **A:** A class-namespaced method with no `self`/`cls`.
2. **Q:** Static vs class method? **A:** Class methods receive `cls`; static methods receive nothing.
3. **Q:** Can a static method access instance attributes? **A:** No, not directly.
4. **Q:** Why use one over a module function? **A:** For logical grouping/namespacing with the class.
5. **Q:** How is it declared? **A:** With the `@staticmethod` decorator.

## 9. Common Mistakes

- Adding `self` to a static method.
- Using static methods where a plain function is clearer.
- Expecting access to instance/class state.
- Overusing them instead of instance/class methods.

## 10. Advanced Notes

- `staticmethod` is itself a descriptor.
- Static methods don't participate in `super()` dispatch by `cls`.
- Since 3.10, `staticmethod` objects are directly callable.
- Prefer class methods when you need the class (e.g., factories).

---

**Topic 10 of 12** in [Python OOP](./README.md) · Follow topics in order.

[← 09 — Method Overloading](./09-method-overloading.md) · [📚 All topics](./README.md) · [11 — Class Methods →](./11-class-methods.md)

[⬅️ Back to Python OOP](./README.md)
