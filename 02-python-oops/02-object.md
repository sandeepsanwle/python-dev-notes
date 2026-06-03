# 02 — Object

> A concrete instance of a class.

> **Learning path:** Topic **2 of 12** · **Previous:** [01 — Class](./01-class.md) · **Next:** [03 — Constructor](./03-constructor.md)

## Difficulty Level

- **Beginner**

## 1. Basic Definition

An **object** is a specific instance of a class, holding its own state (attribute values) while sharing the behavior (methods) defined by its class. In Python, *everything* is an object.

## 2. Simple Explanation

If a class is a blueprint, an **object is an actual house** built from it. You can build many houses, each painted a different color (its own data) but following the same plan.

## 3. Why It Is Used

- To represent individual entities with their own state.
- To interact with data through methods.
- To organize programs around real-world things.

## 4. Key Points

- Created by calling the class: `obj = MyClass()`.
- Each object has its own `__dict__` of instance attributes.
- Objects have identity (`id`), type (`type`), and value.
- Everything in Python (ints, functions, classes) is an object.
- `isinstance(obj, Class)` checks membership.

## 5. Syntax

```python
obj = ClassName(args)
obj.attribute
obj.method()
```

## 6. Example

```python
class Car:
    def __init__(self, brand):
        self.brand = brand
        self.speed = 0
    def accelerate(self, amount):
        self.speed += amount

car1 = Car("Toyota")
car2 = Car("Honda")
car1.accelerate(50)
print(car1.brand, car1.speed)   # Toyota 50
print(car2.brand, car2.speed)   # Honda 0
print(isinstance(car1, Car))    # True
```

## 7. Real World Use Case

- Each logged-in user is a `User` object.
- Each row from a database becomes a model object.
- Game entities, GUI widgets, network connections.

## 8. Interview Questions

1. **Q:** What is an object? **A:** A concrete instance of a class with its own state.
2. **Q:** How do objects differ from each other? **A:** They have independent instance attributes (state) and identity.
3. **Q:** What does "everything is an object" mean? **A:** Functions, classes, modules, and primitives are all objects with attributes/methods.
4. **Q:** How to check an object's type? **A:** `type(obj)` or `isinstance(obj, Class)`.
5. **Q:** Where is instance state stored? **A:** In the object's `__dict__` (unless `__slots__`).

## 9. Common Mistakes

- Sharing mutable state via class attributes by accident.
- Comparing objects with `==` without defining `__eq__`.
- Assuming two objects with equal data are identical (`is`).
- Forgetting each instance has separate state.

## 10. Advanced Notes

- Identity (`is`) vs equality (`==`) — define `__eq__`/`__hash__` for value semantics.
- `__new__` creates the instance; `__init__` initializes it.
- Object lifecycle managed by reference counting + GC.
- `vars(obj)` / `obj.__dict__` inspects instance attributes.

---

**Topic 02 of 12** in [Python OOP](./README.md) · Follow topics in order.

[← 01 — Class](./01-class.md) · [📚 All topics](./README.md) · [03 — Constructor →](./03-constructor.md)

[⬅️ Back to Python OOP](./README.md)
