# 09 — Dependency Injection

> Providing dependencies from the outside.

> **Learning path:** Topic **9 of 13** · **Previous:** [08 — Monkey Patching](./08-monkey-patching.md) · **Next:** [10 — Descriptors](./10-descriptors.md)

## Difficulty Level

- **Advanced**

## 1. Basic Definition

**Dependency Injection (DI)** is a design pattern where an object receives its dependencies from external sources rather than creating them internally, promoting loose coupling and testability.

## 2. Simple Explanation

Instead of a class **building its own tools**, you **hand it the tools** it needs. This makes it easy to swap real tools for fakes (in tests) or alternatives (in different environments).

## 3. Why It Is Used

- To decouple components and ease testing (inject mocks).
- To swap implementations without changing code.
- To follow the Dependency Inversion Principle (SOLID).

## 4. Key Points

- Inject via constructor, method, or setter.
- Depend on abstractions (interfaces/protocols), not concretions.
- Improves testability (pass test doubles).
- Frameworks: FastAPI's `Depends`, `dependency-injector`.
- Don't over-engineer; simple constructor injection is often enough.

## 5. Syntax

```python
class Service:
    def __init__(self, repo):        # dependency injected
        self.repo = repo
```

## 6. Example

```python
from typing import Protocol

class Notifier(Protocol):
    def send(self, msg: str) -> None: ...

class EmailNotifier:
    def send(self, msg): print(f"Email: {msg}")

class FakeNotifier:
    def __init__(self): self.sent = []
    def send(self, msg): self.sent.append(msg)

class OrderService:
    def __init__(self, notifier: Notifier):
        self.notifier = notifier
    def checkout(self):
        self.notifier.send("Order placed")

OrderService(EmailNotifier()).checkout()   # Email: Order placed
# In tests:
fake = FakeNotifier()
OrderService(fake).checkout()
assert fake.sent == ["Order placed"]
```

## 7. Real World Use Case

- FastAPI `Depends` injecting DB sessions and auth.
- Swapping a real payment gateway for a sandbox.
- Injecting repositories/services in clean architecture.

## 8. Interview Questions

1. **Q:** What is dependency injection? **A:** Supplying an object's dependencies externally instead of creating them inside.
2. **Q:** Why use it? **A:** Loose coupling, testability, flexibility.
3. **Q:** Types of DI? **A:** Constructor, setter, and method/interface injection.
4. **Q:** How does it help testing? **A:** You can inject mocks/fakes for dependencies.
5. **Q:** Relation to SOLID? **A:** It implements the Dependency Inversion Principle.

## 9. Common Mistakes

- Creating dependencies inside the class (tight coupling).
- Over-using DI frameworks for simple apps.
- Injecting concrete classes instead of abstractions.
- Hidden global state masquerading as dependencies.

## 10. Advanced Notes

- `Protocol` enables structural typing for injected dependencies.
- DI containers manage object lifecycles/scopes.
- FastAPI's dependency system supports caching and sub-dependencies.
- Service locator is a related (often discouraged) alternative.

---

**Topic 09 of 13** in [Python Advanced](./README.md) · Follow topics in order.

[← 08 — Monkey Patching](./08-monkey-patching.md) · [📚 All topics](./README.md) · [10 — Descriptors →](./10-descriptors.md)

[⬅️ Back to Python Advanced](./README.md)
