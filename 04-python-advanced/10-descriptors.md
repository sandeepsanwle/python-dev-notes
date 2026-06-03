# 10 — Descriptors

> Objects that control attribute access.

> **Learning path:** Topic **10 of 13** · **Previous:** [09 — Dependency Injection](./09-dependency-injection.md) · **Next:** [11 — Metaclasses](./11-metaclasses.md)

## Difficulty Level

- **Advanced**

## 1. Basic Definition

A **descriptor** is an object defining `__get__`, `__set__`, and/or `__delete__`, allowing it to customize what happens when an attribute is accessed, set, or deleted on its owner class.

## 2. Simple Explanation

A descriptor is a **smart attribute** — instead of just storing a value, it runs your code when read or written (e.g., validating, computing, logging). It's the magic behind `@property`.

## 3. Why It Is Used

- To add validation/computation on attribute access.
- To implement reusable managed attributes.
- It underpins `property`, methods, `classmethod`, `staticmethod`.

## 4. Key Points

- **Data descriptor**: defines `__set__`/`__delete__` (takes priority over instance dict).
- **Non-data descriptor**: defines only `__get__`.
- `__set_name__` captures the attribute name automatically.
- `property` is the simplest descriptor.
- Stored on the class, not the instance.

## 5. Syntax

```python
class Descriptor:
    def __set_name__(self, owner, name): self.name = name
    def __get__(self, obj, owner): ...
    def __set__(self, obj, value): ...
```

## 6. Example

```python
class Positive:
    def __set_name__(self, owner, name):
        self.name = f"_{name}"
    def __get__(self, obj, owner):
        return getattr(obj, self.name)
    def __set__(self, obj, value):
        if value <= 0:
            raise ValueError("must be positive")
        setattr(obj, self.name, value)

class Account:
    balance = Positive()
    def __init__(self, balance):
        self.balance = balance

a = Account(100)
print(a.balance)        # 100
# Account(-5)           # ValueError
```

## 7. Real World Use Case

- ORM model fields (Django/SQLAlchemy columns).
- Reusable validated attributes (typed fields).
- Lazy/computed properties and caching.

## 8. Interview Questions

1. **Q:** What is a descriptor? **A:** An object with `__get__`/`__set__`/`__delete__` controlling attribute access.
2. **Q:** Data vs non-data descriptor? **A:** Data defines `__set__`/`__delete__` (higher priority); non-data only `__get__`.
3. **Q:** How does `property` relate? **A:** `property` is a built-in data descriptor.
4. **Q:** What is `__set_name__`? **A:** A hook giving the descriptor the attribute name it's bound to.
5. **Q:** Where are descriptor instances stored? **A:** On the class, shared across instances.

## 9. Common Mistakes

- Storing state on the descriptor instead of the instance (shared across instances).
- Confusing data vs non-data precedence.
- Forgetting `__set_name__`, hardcoding names.
- Infinite recursion by accessing the same managed attribute.

## 10. Advanced Notes

- Methods are non-data descriptors (functions implement `__get__`).
- Lookup order: data descriptor → instance dict → non-data descriptor.
- `functools.cached_property` is a non-data descriptor that caches.
- Descriptors power much of Python's attribute machinery.

---

**Topic 10 of 13** in [Python Advanced](./README.md) · Follow topics in order.

[← 09 — Dependency Injection](./09-dependency-injection.md) · [📚 All topics](./README.md) · [11 — Metaclasses →](./11-metaclasses.md)

[⬅️ Back to Python Advanced](./README.md)
