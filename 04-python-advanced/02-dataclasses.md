# 02 — Dataclasses

> Boilerplate-free classes for storing data.

> **Learning path:** Topic **2 of 13** · **Previous:** [01 — Type Hinting](./01-type-hinting.md) · **Next:** [03 — Pydantic](./03-pydantic.md)

## Difficulty Level

- **Advanced**

## 1. Basic Definition

A **dataclass** is a class decorated with `@dataclass` that auto-generates boilerplate methods (`__init__`, `__repr__`, `__eq__`) from type-annotated class attributes, introduced in Python 3.7.

## 2. Simple Explanation

A dataclass writes the **boring repetitive code for you**. Declare the fields with types, and Python builds the constructor, printing, and comparison automatically.

## 3. Why It Is Used

- To reduce boilerplate for data-holding classes.
- To get readable `repr` and value-based equality for free.
- To define structured records cleanly.

## 4. Key Points

- Decorate with `@dataclass`; annotate fields with types.
- Auto-generates `__init__`, `__repr__`, `__eq__` (and more, optionally).
- `field(default_factory=...)` for mutable defaults.
- `frozen=True` makes instances immutable/hashable.
- `__post_init__` for post-construction logic.

## 5. Syntax

```python
from dataclasses import dataclass, field

@dataclass
class Point:
    x: int
    y: int = 0
    tags: list = field(default_factory=list)
```

## 6. Example

```python
from dataclasses import dataclass, field

@dataclass(order=True, frozen=True)
class Product:
    name: str
    price: float
    tags: tuple = field(default_factory=tuple)

p1 = Product("Book", 12.99)
p2 = Product("Book", 12.99)
print(p1)            # Product(name='Book', price=12.99, tags=())
print(p1 == p2)      # True (value equality)
# p1.price = 5       # FrozenInstanceError
```

## 7. Real World Use Case

- Configuration objects and DTOs.
- Representing API/database records.
- Value objects in domain models.

## 8. Interview Questions

1. **Q:** What does `@dataclass` generate? **A:** `__init__`, `__repr__`, `__eq__` (and `__hash__`/ordering if configured).
2. **Q:** How to set a mutable default? **A:** `field(default_factory=list)` — never `= []`.
3. **Q:** What does `frozen=True` do? **A:** Makes instances immutable and hashable.
4. **Q:** Dataclass vs namedtuple? **A:** Dataclasses are mutable by default, support defaults/methods; namedtuples are immutable tuples.
5. **Q:** What is `__post_init__`? **A:** A hook running after the generated `__init__` for validation/derived fields.

## 9. Common Mistakes

- Using `= []` as a default (shared mutable) instead of `default_factory`.
- Expecting `frozen` instances to be mutable.
- Forgetting type annotations (fields require them).
- Comparing dataclasses of different types expecting equality.

## 10. Advanced Notes

- `dataclasses.field` controls `repr`, `compare`, `init`, metadata.
- `asdict`/`astuple` convert instances.
- `slots=True` (3.10+) reduces memory.
- Pydantic / `attrs` offer validation and richer features.

---

**Topic 02 of 13** in [Python Advanced](./README.md) · Follow topics in order.

[← 01 — Type Hinting](./01-type-hinting.md) · [📚 All topics](./README.md) · [03 — Pydantic →](./03-pydantic.md)

[⬅️ Back to Python Advanced](./README.md)
