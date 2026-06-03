# 12 — SOLID Principles

> Five principles for maintainable OOP design.

> **Learning path:** Topic **12 of 12** · **Previous:** [11 — Class Methods](./11-class-methods.md) · **Next:** [Python Intermediate](../03-python-intermediate/README.md)

## Difficulty Level

- **Advanced**

## 1. Basic Definition

**SOLID** is an acronym for five object-oriented design principles — Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, and Dependency Inversion — that promote maintainable, flexible, and scalable software.

## 2. Simple Explanation

SOLID is a **checklist for clean class design**. Follow it and your code stays easy to change, test, and extend instead of becoming a tangled mess.

## 3. Why It Is Used

- To reduce coupling and increase cohesion.
- To make code easier to extend without breaking it.
- To improve testability and maintainability.

## 4. Key Points

| Letter | Principle | Idea |
| --- | --- | --- |
| **S** | Single Responsibility | A class should have one reason to change. |
| **O** | Open/Closed | Open for extension, closed for modification. |
| **L** | Liskov Substitution | Subtypes must be substitutable for their base types. |
| **I** | Interface Segregation | Many specific interfaces beat one fat interface. |
| **D** | Dependency Inversion | Depend on abstractions, not concretions. |

## 5. Syntax

```python
# D: depend on an abstraction (Protocol), inject it
from typing import Protocol
class Storage(Protocol):
    def save(self, data: str) -> None: ...
```

## 6. Example

```python
from typing import Protocol

# S + D: Report does one thing; storage is injected via an abstraction
class Storage(Protocol):
    def save(self, data: str) -> None: ...

class FileStorage:
    def save(self, data): print(f"Saved to file: {data}")

class S3Storage:
    def save(self, data): print(f"Saved to S3: {data}")

class Report:
    def __init__(self, storage: Storage):   # Dependency Inversion
        self.storage = storage
    def generate(self, data):
        self.storage.save(data)              # Single Responsibility

Report(FileStorage()).generate("sales")
Report(S3Storage()).generate("sales")        # Open/Closed: new storage, no change to Report
```

## 7. Real World Use Case

- Designing service/repository layers in web apps.
- Plugin architectures (Open/Closed).
- Swappable backends (storage, payment) via Dependency Inversion.

## 8. Interview Questions

1. **Q:** What does SOLID stand for? **A:** Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, Dependency Inversion.
2. **Q:** Explain Single Responsibility. **A:** A class should have only one reason to change (one job).
3. **Q:** What is the Liskov Substitution Principle? **A:** Subclasses must be usable anywhere their base class is, without breaking behavior.
4. **Q:** Open/Closed in practice? **A:** Add features via new code (subclasses/plugins), not by editing existing tested code.
5. **Q:** Dependency Inversion example? **A:** Inject an interface/Protocol instead of a concrete class.

## 9. Common Mistakes

- God classes that violate Single Responsibility.
- Editing core code for every new feature (violates Open/Closed).
- Subclasses that break parent expectations (LSP violations).
- Fat interfaces forcing unused method implementations.

## 10. Advanced Notes

- SOLID complements design patterns (Strategy, Factory, Adapter).
- `Protocol` enables Dependency Inversion without inheritance.
- Over-applying SOLID can cause over-engineering — balance pragmatically.
- Pairs well with clean/hexagonal architecture.

---

**Topic 12 of 12** in [Python OOP](./README.md) · Follow topics in order.

[← 11 — Class Methods](./11-class-methods.md) · [📚 All topics](./README.md)

[⬅️ Back to Python OOP](./README.md)
