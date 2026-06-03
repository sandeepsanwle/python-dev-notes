# 11 — Metaclasses

> Classes that create classes.

> **Learning path:** Topic **11 of 13** · **Previous:** [10 — Descriptors](./10-descriptors.md) · **Next:** [12 — Profiling](./12-profiling.md)

## Difficulty Level

- **Advanced**

## 1. Basic Definition

A **metaclass** is the class of a class — it defines how classes themselves are constructed. By default, classes are instances of `type`; customizing the metaclass lets you control class creation.

## 2. Simple Explanation

If a class is a **factory that builds objects**, a metaclass is the **factory that builds those factories**. It runs when a class is *defined*, letting you inspect or modify it automatically.

## 3. Why It Is Used

- To enforce coding rules across many classes (e.g., required methods).
- To auto-register classes (plugins, ORMs).
- To inject or modify attributes at class creation.

## 4. Key Points

- Everything is an object; classes are instances of `type`.
- `type(name, bases, namespace)` creates a class dynamically.
- Define a metaclass by subclassing `type` and overriding `__new__`/`__init__`.
- Use `class Foo(metaclass=Meta):`.
- Often overkill — prefer decorators or `__init_subclass__` when possible.

## 5. Syntax

```python
class Meta(type):
    def __new__(mcs, name, bases, namespace):
        # customize class creation
        return super().__new__(mcs, name, bases, namespace)

class MyClass(metaclass=Meta):
    ...
```

## 6. Example

```python
class AutoRegister(type):
    registry = {}
    def __new__(mcs, name, bases, ns):
        cls = super().__new__(mcs, name, bases, ns)
        if bases:                      # skip the base class
            AutoRegister.registry[name] = cls
        return cls

class Plugin(metaclass=AutoRegister):
    pass

class EmailPlugin(Plugin): pass
class SmsPlugin(Plugin): pass

print(AutoRegister.registry)   # {'EmailPlugin': ..., 'SmsPlugin': ...}
```

## 7. Real World Use Case

- Django/SQLAlchemy ORMs build model classes via metaclasses.
- Plugin auto-registration frameworks.
- Enforcing interface contracts (ABCMeta).

## 8. Interview Questions

1. **Q:** What is a metaclass? **A:** The class of a class; it controls class creation (`type` by default).
2. **Q:** How do you create a class dynamically? **A:** `type(name, bases, dict)`.
3. **Q:** `__new__` vs `__init__` in a metaclass? **A:** `__new__` creates the class object; `__init__` initializes it.
4. **Q:** Alternative to metaclasses? **A:** Class decorators or `__init_subclass__`.
5. **Q:** Where are metaclasses used in real frameworks? **A:** ORMs (Django, SQLAlchemy), ABCs, serializers.

## 9. Common Mistakes

- Using metaclasses where a decorator suffices (over-engineering).
- Metaclass conflicts in multiple inheritance.
- Forgetting to call `super().__new__`.
- Hard-to-debug "magic" that confuses teammates.

## 10. Advanced Notes

- `__init_subclass__` and `__set_name__` cover many metaclass use cases more simply.
- `ABCMeta` enables abstract base classes.
- Metaclass MRO and conflicts require careful design.
- `type` itself is its own metaclass (`type(type) is type`).

---

**Topic 11 of 13** in [Python Advanced](./README.md) · Follow topics in order.

[← 10 — Descriptors](./10-descriptors.md) · [📚 All topics](./README.md) · [12 — Profiling →](./12-profiling.md)

[⬅️ Back to Python Advanced](./README.md)
