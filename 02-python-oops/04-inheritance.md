# 04 — Inheritance

> Reusing and extending existing classes.

> **Learning path:** Topic **4 of 12** · **Previous:** [03 — Constructor](./03-constructor.md) · **Next:** [05 — Polymorphism](./05-polymorphism.md)

## Difficulty Level

- **Beginner / Intermediate**

## 1. Basic Definition

**Inheritance** is an OOP mechanism where a class (child/subclass) derives attributes and methods from another class (parent/superclass), enabling code reuse and an "is-a" relationship.

## 2. Simple Explanation

Inheritance is like a **child inheriting traits from a parent**. A `Dog` is an `Animal`, so it automatically gets animal behaviors and can add its own.

## 3. Why It Is Used

- To reuse common code across related classes.
- To model "is-a" hierarchies.
- To extend or specialize existing behavior.

## 4. Key Points

- `class Child(Parent):` establishes inheritance.
- `super()` calls the parent's methods.
- Supports single, multiple, and multilevel inheritance.
- MRO (Method Resolution Order) determines lookup (C3 linearization).
- Prefer composition over inheritance when "is-a" doesn't fit.

## 5. Syntax

```python
class Parent:
    def greet(self): return "Hi"

class Child(Parent):
    def greet(self):
        return super().greet() + " from child"
```

## 6. Example

```python
class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):
        return "Some sound"

class Dog(Animal):
    def speak(self):
        return "Woof"

class Cat(Animal):
    def speak(self):
        return "Meow"

for a in (Dog("Rex"), Cat("Mia")):
    print(a.name, a.speak())   # Rex Woof / Mia Meow
```

## 7. Real World Use Case

- Framework base classes (Django's `models.Model`).
- A `PaymentMethod` base with `CreditCard`/`PayPal` subclasses.
- Exception hierarchies.

## 8. Interview Questions

1. **Q:** What is inheritance? **A:** Deriving a class from another to reuse/extend its members.
2. **Q:** What does `super()` do? **A:** Calls methods from the parent class following the MRO.
3. **Q:** What is MRO? **A:** Method Resolution Order — the sequence Python searches for methods (C3 linearization).
4. **Q:** What is the diamond problem? **A:** Ambiguity in multiple inheritance; Python resolves it via MRO.
5. **Q:** Composition vs inheritance? **A:** Composition (has-a) is often more flexible than inheritance (is-a).

## 9. Common Mistakes

- Deep inheritance hierarchies (fragile, hard to follow).
- Forgetting `super().__init__()`.
- Using inheritance where composition fits better.
- Overriding methods with incompatible signatures.

## 10. Advanced Notes

- View MRO via `Class.__mro__` or `Class.mro()`.
- Mixins add reusable behavior via multiple inheritance.
- Abstract base classes enforce interfaces.
- Liskov Substitution Principle should guide subclassing.

---

**Topic 04 of 12** in [Python OOP](./README.md) · Follow topics in order.

[← 03 — Constructor](./03-constructor.md) · [📚 All topics](./README.md) · [05 — Polymorphism →](./05-polymorphism.md)

[⬅️ Back to Python OOP](./README.md)
