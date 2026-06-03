# 03 — Constructor

> The method that initializes new objects.

> **Learning path:** Topic **3 of 12** · **Previous:** [02 — Object](./02-object.md) · **Next:** [04 — Inheritance](./04-inheritance.md)

## Difficulty Level

- **Beginner**

## 1. Basic Definition

A **constructor** is a special method (`__init__`) automatically called when an object is created, used to initialize the instance's attributes. `__new__` actually creates the instance; `__init__` initializes it.

## 2. Simple Explanation

The constructor is the **setup routine** that runs the moment an object is born — it gives the new object its starting values.

## 3. Why It Is Used

- To set initial state for each new object.
- To validate or compute starting attributes.
- To require necessary data at creation time.

## 4. Key Points

- `__init__(self, ...)` runs after object creation.
- `self` is the new instance; assign attributes via `self.x = ...`.
- `__new__` is the true creator (rarely overridden).
- Default values make parameters optional.
- No explicit `return` (other than `None`) in `__init__`.

## 5. Syntax

```python
class MyClass:
    def __init__(self, x, y=0):
        self.x = x
        self.y = y
```

## 6. Example

```python
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        if balance < 0:
            raise ValueError("Balance cannot be negative")

acc = BankAccount("Sam", 100)
print(acc.owner, acc.balance)   # Sam 100

acc2 = BankAccount("Ana")       # uses default balance
print(acc2.balance)             # 0
```

## 7. Real World Use Case

- Initializing a database connection object with credentials.
- Setting up a model with required fields.
- Validating inputs at object creation.

## 8. Interview Questions

1. **Q:** What is `__init__`? **A:** The initializer method called after an instance is created.
2. **Q:** `__new__` vs `__init__`? **A:** `__new__` creates the instance; `__init__` initializes it.
3. **Q:** Can `__init__` return a value? **A:** Only `None`; returning anything else raises `TypeError`.
4. **Q:** Are constructors inherited? **A:** Yes; call `super().__init__()` to invoke the parent's.
5. **Q:** Can you have multiple constructors? **A:** Not directly; use default args or `@classmethod` factory methods.

## 9. Common Mistakes

- Forgetting `self` for attribute assignment.
- Mutable default arguments in `__init__`.
- Forgetting `super().__init__()` in subclasses.
- Doing heavy/blocking work in the constructor.

## 10. Advanced Notes

- Use `@classmethod` factory methods for alternative constructors.
- `__init__` isn't called if `__new__` returns a different type.
- Dataclasses auto-generate `__init__`.
- `__post_init__` runs after a dataclass's generated init.

---

**Topic 03 of 12** in [Python OOP](./README.md) · Follow topics in order.

[← 02 — Object](./02-object.md) · [📚 All topics](./README.md) · [04 — Inheritance →](./04-inheritance.md)

[⬅️ Back to Python OOP](./README.md)
