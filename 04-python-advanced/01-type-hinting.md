# 01 — Type Hinting

> Optional static typing for Python.

> **Learning path:** Topic **1 of 13** · **Previous:** None (start here) · **Next:** [02 — Dataclasses](./02-dataclasses.md)

## Difficulty Level

- **Advanced**

## 1. Basic Definition

**Type hints** are optional annotations specifying the expected types of variables, parameters, and return values, enabling static analysis tools (mypy, pyright) to catch type errors without affecting runtime behavior.

## 2. Simple Explanation

Type hints are **labels on your code** saying "this should be an int, this returns a string." Python ignores them at runtime, but tools and editors use them to catch mistakes and help you.

## 3. Why It Is Used

- To catch bugs early via static analysis.
- To improve IDE autocompletion and refactoring.
- To document expected types as living code.

## 4. Key Points

- Hints are not enforced at runtime by default.
- Use the `typing` module: `Optional`, `Union`, `List`, `Dict`, `Callable`, `Any`.
- Modern syntax: `list[int]`, `dict[str, int]`, `int | None` (3.10+).
- Tools: `mypy`, `pyright`, `pyre` perform checking.
- Use `from __future__ import annotations` for lazy evaluation.

## 5. Syntax

```python
def greet(name: str, times: int = 1) -> str:
    return f"Hi {name}! " * times

x: int = 5
names: list[str] = []
maybe: int | None = None
```

## 6. Example

```python
from typing import Optional, Callable

def apply(func: Callable[[int], int], value: int) -> int:
    return func(value)

def find_user(uid: int) -> Optional[dict]:
    return {"id": uid} if uid > 0 else None

print(apply(lambda x: x * 2, 5))   # 10
print(find_user(-1))               # None
```

## 7. Real World Use Case

- Large codebases use mypy in CI to prevent type bugs.
- FastAPI uses hints to validate requests and generate docs.
- Pydantic uses hints for data validation.

## 8. Interview Questions

1. **Q:** Are type hints enforced at runtime? **A:** No, unless you use a library like Pydantic or `typeguard`.
2. **Q:** `Optional[X]` meaning? **A:** `X | None` — value may be of type X or None.
3. **Q:** What tools check types? **A:** mypy, pyright, pyre.
4. **Q:** `Any` vs `object`? **A:** `Any` disables checking; `object` is the base type with limited operations.
5. **Q:** What is a `TypeVar`? **A:** A variable for writing generic, type-preserving functions/classes.

## 9. Common Mistakes

- Believing hints enforce types at runtime.
- Overusing `Any`, defeating the purpose.
- Forgetting return type annotations.
- Mixing old (`List`) and new (`list`) syntax inconsistently.

## 10. Advanced Notes

- Generics with `TypeVar`, `Generic`, and `ParamSpec`.
- `Protocol` enables structural (duck) typing.
- `Literal`, `TypedDict`, `Annotated`, `Self`, `overload` for precise APIs.
- `typing.cast` and `# type: ignore` for escape hatches.

---

**Topic 01 of 13** in [Python Advanced](./README.md) · Follow topics in order.

[📚 All topics](./README.md) · [02 — Dataclasses →](./02-dataclasses.md)

[⬅️ Back to Python Advanced](./README.md)
