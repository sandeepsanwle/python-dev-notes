# 08 — Monkey Patching

> Modifying code at runtime.

> **Learning path:** Topic **8 of 13** · **Previous:** [07 — Async Programming](./07-async-programming.md) · **Next:** [09 — Dependency Injection](./09-dependency-injection.md)

## Difficulty Level

- **Advanced**

## 1. Basic Definition

**Monkey patching** is the dynamic modification or replacement of classes, methods, or modules at runtime, without altering the original source code.

## 2. Simple Explanation

It's **swapping a part while the engine runs** — you replace a function or method on the fly, often to fix bugs, add behavior, or stub things out in tests.

## 3. Why It Is Used

- To patch third-party bugs without forking.
- To mock/stub dependencies in tests.
- To add or alter behavior dynamically.

## 4. Key Points

- Possible because Python objects are mutable at runtime.
- Powerful but risky — can cause hard-to-trace bugs.
- Common in testing (`unittest.mock.patch`).
- Prefer explicit design (DI, subclassing) when feasible.
- Document any monkey patches clearly.

## 5. Syntax

```python
import module
module.func = new_func           # replace a function
SomeClass.method = new_method    # replace a method
```

## 6. Example

```python
class Service:
    def fetch(self):
        return "real data"

# Monkey patch for testing
def fake_fetch(self):
    return "mock data"

Service.fetch = fake_fetch
print(Service().fetch())     # mock data

# With unittest.mock
from unittest.mock import patch
with patch.object(Service, "fetch", return_value="patched"):
    print(Service().fetch()) # patched
```

## 7. Real World Use Case

- `gevent` monkey-patches the standard library for cooperative I/O.
- Mocking network/database calls in unit tests.
- Hotfixing a third-party library bug in production.

## 8. Interview Questions

1. **Q:** What is monkey patching? **A:** Runtime modification of code/objects without changing source.
2. **Q:** Why is it risky? **A:** It hides behavior, breaks expectations, and complicates debugging.
3. **Q:** Where is it commonly acceptable? **A:** Tests (mocking) and targeted hotfixes.
4. **Q:** How does `mock.patch` relate? **A:** It's controlled, scoped monkey patching for tests.
5. **Q:** Safer alternatives? **A:** Dependency injection, subclassing, configuration.

## 9. Common Mistakes

- Leaving patches applied globally (leaking into other tests).
- Patching in production without documentation.
- Patching the wrong reference (import location matters).
- Creating fragile coupling to internals.

## 10. Advanced Notes

- "Patch where it's looked up, not where it's defined."
- `mock.patch` auto-undoes patches via context manager/decorator.
- Import-time patching (gevent) must run before other imports.
- Overuse signals a design smell — refactor toward seams/DI.

---

**Topic 08 of 13** in [Python Advanced](./README.md) · Follow topics in order.

[← 07 — Async Programming](./07-async-programming.md) · [📚 All topics](./README.md) · [09 — Dependency Injection →](./09-dependency-injection.md)

[⬅️ Back to Python Advanced](./README.md)
