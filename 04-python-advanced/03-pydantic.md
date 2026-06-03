# 03 — Pydantic

> Data validation using Python type hints.

> **Learning path:** Topic **3 of 13** · **Previous:** [02 — Dataclasses](./02-dataclasses.md) · **Next:** [04 — GIL](./04-gil.md)

## Difficulty Level

- **Advanced**

## 1. Basic Definition

**Pydantic** is a data validation and settings management library that uses Python type hints to validate, parse, and serialize data at runtime, raising clear errors on invalid input.

## 2. Simple Explanation

Pydantic is a **strict bouncer for your data**: define a model with types, and it checks every incoming value, converts it when sensible, and rejects anything that doesn't fit.

## 3. Why It Is Used

- To validate external/untrusted input (APIs, config, forms).
- To parse and coerce data automatically.
- It powers FastAPI request/response models.

## 4. Key Points

- Define models by subclassing `BaseModel`.
- Validates and coerces types at instantiation.
- Raises `ValidationError` with detailed messages.
- v2 is significantly faster (Rust core).
- `Field`, validators, and `BaseSettings` (pydantic-settings) extend it.

## 5. Syntax

```python
from pydantic import BaseModel, Field

class User(BaseModel):
    name: str
    age: int = Field(gt=0)
    email: str | None = None
```

## 6. Example

```python
from pydantic import BaseModel, Field, ValidationError

class User(BaseModel):
    name: str
    age: int = Field(gt=0, le=120)

u = User(name="Sam", age="30")   # "30" coerced to int 30
print(u.age, type(u.age))        # 30 <class 'int'>
print(u.model_dump())            # {'name': 'Sam', 'age': 30}

try:
    User(name="Bad", age=-5)
except ValidationError as e:
    print(e)                     # age must be > 0
```

## 7. Real World Use Case

- FastAPI request/response validation and OpenAPI docs.
- Loading and validating environment-based settings.
- Validating data pipeline inputs.

## 8. Interview Questions

1. **Q:** What problem does Pydantic solve? **A:** Runtime validation/parsing of data using type hints.
2. **Q:** What happens on invalid data? **A:** Raises `ValidationError` with field-level detail.
3. **Q:** Dataclass vs Pydantic model? **A:** Dataclasses don't validate; Pydantic validates and coerces.
4. **Q:** How to add custom validation? **A:** Use `@field_validator`/`@model_validator` (v2).
5. **Q:** How to serialize a model? **A:** `model_dump()` / `model_dump_json()`.

## 9. Common Mistakes

- Mixing v1 and v2 APIs (`.dict()` vs `.model_dump()`).
- Expecting strict typing where coercion happens (use `strict=True`).
- Heavy validators causing performance issues.
- Forgetting `Optional`/defaults for optional fields.

## 10. Advanced Notes

- v2 uses a Rust-based core (`pydantic-core`) for speed.
- `computed_field`, `model_config`, custom serializers.
- `TypeAdapter` validates arbitrary types without a model.
- Integrates with FastAPI, SQLModel, and settings management.

---

**Topic 03 of 13** in [Python Advanced](./README.md) · Follow topics in order.

[← 02 — Dataclasses](./02-dataclasses.md) · [📚 All topics](./README.md) · [04 — GIL →](./04-gil.md)

[⬅️ Back to Python Advanced](./README.md)
