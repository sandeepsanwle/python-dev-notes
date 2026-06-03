# 08 — Method Overriding

> Redefining a parent method in a subclass.

> **Learning path:** Topic **8 of 12** · **Previous:** [07 — Encapsulation](./07-encapsulation.md) · **Next:** [09 — Method Overloading](./09-method-overloading.md)

## Difficulty Level

- **Intermediate**

## 1. Basic Definition

**Method overriding** occurs when a subclass provides its own implementation of a method already defined in its parent class, replacing the inherited behavior for instances of the subclass.

## 2. Simple Explanation

Overriding is **a child doing a chore their own way** instead of how the parent taught them. Same method name, different (specialized) behavior.

## 3. Why It Is Used

- To specialize or customize inherited behavior.
- To implement polymorphism.
- To extend a parent method (via `super()`).

## 4. Key Points

- Same method name and signature as the parent.
- Subclass version is used for subclass instances.
- Call the parent version with `super().method()`.
- Enables runtime polymorphism.
- Commonly overrides dunders (`__str__`, `__eq__`).

## 5. Syntax

```python
class Parent:
    def run(self): return "parent"

class Child(Parent):
    def run(self):
        return "child + " + super().run()
```

## 6. Example

```python
class Employee:
    def __init__(self, name, salary):
        self.name, self.salary = name, salary
    def pay(self):
        return self.salary

class Manager(Employee):
    def pay(self):                          # override
        return super().pay() + 1000         # extend parent

print(Employee("Sam", 5000).pay())   # 5000
print(Manager("Ana", 5000).pay())    # 6000
```

## 7. Real World Use Case

- Overriding `__str__` for readable object printing.
- Customizing framework hooks (Django's `save()`).
- Specializing a base algorithm step (template method).

## 8. Interview Questions

1. **Q:** What is method overriding? **A:** A subclass redefining a parent method with the same name/signature.
2. **Q:** How to call the parent version? **A:** `super().method()`.
3. **Q:** Overriding vs overloading? **A:** Overriding redefines in a subclass; overloading defines multiple signatures (not native in Python).
4. **Q:** Is overriding runtime or compile-time? **A:** Runtime (dynamic dispatch).
5. **Q:** Which dunder is commonly overridden? **A:** `__str__`, `__repr__`, `__eq__`.

## 9. Common Mistakes

- Changing the signature incompatibly (violates LSP).
- Forgetting `super()` when extension was intended.
- Accidentally shadowing instead of overriding (typos).
- Overriding without preserving the parent's contract.

## 10. Advanced Notes

- `super()` follows the MRO, important in multiple inheritance.
- Template Method pattern relies on overriding hooks.
- Overriding `__eq__` should pair with `__hash__`.
- Abstract methods force overriding in concrete subclasses.

---

**Topic 08 of 12** in [Python OOP](./README.md) · Follow topics in order.

[← 07 — Encapsulation](./07-encapsulation.md) · [📚 All topics](./README.md) · [09 — Method Overloading →](./09-method-overloading.md)

[⬅️ Back to Python OOP](./README.md)
