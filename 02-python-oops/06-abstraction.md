# 06 — Abstraction

> Hiding complexity behind a simple interface.

> **Learning path:** Topic **6 of 12** · **Previous:** [05 — Polymorphism](./05-polymorphism.md) · **Next:** [07 — Encapsulation](./07-encapsulation.md)

## Difficulty Level

- **Intermediate**

## 1. Basic Definition

**Abstraction** is the OOP principle of exposing only essential features of an object while hiding the underlying implementation details, often realized via abstract base classes (ABCs).

## 2. Simple Explanation

Abstraction is like **driving a car**: you use the steering wheel and pedals (interface) without knowing how the engine works (implementation). You focus on *what* it does, not *how*.

## 3. Why It Is Used

- To reduce complexity and expose clean interfaces.
- To enforce contracts that subclasses must implement.
- To decouple usage from implementation.

## 4. Key Points

- Use the `abc` module: `ABC` and `@abstractmethod`.
- Abstract classes can't be instantiated directly.
- Subclasses must implement all abstract methods.
- Defines a contract/interface.
- Different from encapsulation (which hides data).

## 5. Syntax

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self): ...
```

## 6. Example

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self): ...

class Circle(Shape):
    def __init__(self, r): self.r = r
    def area(self): return 3.14159 * self.r ** 2

class Square(Shape):
    def __init__(self, s): self.s = s
    def area(self): return self.s ** 2

for shape in (Circle(2), Square(3)):
    print(round(shape.area(), 2))   # 12.57 / 9
# Shape()  -> TypeError: can't instantiate abstract class
```

## 7. Real World Use Case

- Defining a `Repository` interface implemented by SQL/NoSQL backends.
- Plugin contracts ensuring required methods exist.
- Payment/notification provider interfaces.

## 8. Interview Questions

1. **Q:** What is abstraction? **A:** Hiding implementation and exposing only essential behavior.
2. **Q:** How to create an abstract class? **A:** Subclass `ABC` and decorate methods with `@abstractmethod`.
3. **Q:** Can you instantiate an abstract class? **A:** No, not while it has unimplemented abstract methods.
4. **Q:** Abstraction vs encapsulation? **A:** Abstraction hides complexity (what/how); encapsulation hides data/state.
5. **Q:** Why use ABCs? **A:** To enforce a consistent interface across implementations.

## 9. Common Mistakes

- Trying to instantiate an abstract class.
- Forgetting to implement an abstract method in a subclass.
- Confusing abstraction with encapsulation.
- Over-abstracting simple code.

## 10. Advanced Notes

- `abc.abstractmethod` combines with `@property`, `@classmethod`.
- `Protocol` offers abstraction via structural typing (no inheritance needed).
- `register()` allows virtual subclassing.
- ABCs support `__subclasshook__` for custom isinstance behavior.

---

**Topic 06 of 12** in [Python OOP](./README.md) · Follow topics in order.

[← 05 — Polymorphism](./05-polymorphism.md) · [📚 All topics](./README.md) · [07 — Encapsulation →](./07-encapsulation.md)

[⬅️ Back to Python OOP](./README.md)
