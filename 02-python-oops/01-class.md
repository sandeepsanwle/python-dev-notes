# 01 — Class

> A blueprint for creating objects.

> **Learning path:** Topic **1 of 12** · **Previous:** None (start here) · **Next:** [02 — Object](./02-object.md)

## Difficulty Level

- **Beginner**

## 1. Basic Definition

A **class** is a user-defined blueprint or template that bundles data (attributes) and behavior (methods) together, from which objects (instances) are created.

## 2. Simple Explanation

A class is like an **architectural blueprint** for a house. The blueprint isn't a house, but you can build many houses (objects) from it, each with its own details.

## 3. Why It Is Used

- To model real-world entities (User, Product, Car).
- To group related data and behavior.
- To enable reuse, encapsulation, and abstraction.

## 4. Key Points

- Defined with the `class` keyword (PascalCase names).
- Contains attributes (data) and methods (functions).
- `self` refers to the current instance.
- Class attributes are shared; instance attributes are per-object.
- Instantiate with `ClassName()`.

## 5. Syntax

```python
class ClassName:
    class_attr = "shared"
    def __init__(self, value):
        self.instance_attr = value
    def method(self):
        return self.instance_attr
```

## 6. Example

```python
class Dog:
    species = "Canis familiaris"     # class attribute
    def __init__(self, name):
        self.name = name              # instance attribute
    def bark(self):
        return f"{self.name} says Woof!"

d = Dog("Rex")
print(d.bark())          # Rex says Woof!
print(d.species)         # Canis familiaris
```

## 7. Real World Use Case

- Modeling database entities (ORM models).
- Representing UI components, game characters.
- Encapsulating business logic (OrderService).

## 8. Interview Questions

1. **Q:** Class vs object? **A:** A class is the blueprint; an object is a concrete instance of it.
2. **Q:** What is `self`? **A:** A reference to the current instance, passed automatically.
3. **Q:** Class attribute vs instance attribute? **A:** Class attributes are shared across instances; instance attributes are per-object.
4. **Q:** How do you create an instance? **A:** Call the class: `obj = ClassName()`.
5. **Q:** What is `__init__`? **A:** The constructor that initializes a new instance.

## 9. Common Mistakes

- Forgetting `self` in method definitions.
- Mutating a shared mutable class attribute unintentionally.
- Confusing class and instance scope.
- Using non-PascalCase class names.

## 10. Advanced Notes

- Classes are objects too (instances of `type`).
- `__slots__` restricts attributes and saves memory.
- Dunder methods (`__str__`, `__eq__`, `__len__`) customize behavior.
- Class bodies execute at definition time.

---

**Topic 01 of 12** in [Python OOP](./README.md) · Follow topics in order.

[📚 All topics](./README.md) · [02 — Object →](./02-object.md)

[⬅️ Back to Python OOP](./README.md)
