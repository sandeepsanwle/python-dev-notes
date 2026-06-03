# 09 — Method Overloading

> Multiple behaviors for the same method name.

> **Learning path:** Topic **9 of 12** · **Previous:** [08 — Method Overriding](./08-method-overriding.md) · **Next:** [10 — Static Methods](./10-static-methods.md)

## Difficulty Level

- **Intermediate**

## 1. Basic Definition

**Method overloading** is defining multiple methods with the same name but different parameters. Python does **not** support traditional overloading natively; it is emulated using default arguments, `*args`, or `functools.singledispatch`.

## 2. Simple Explanation

Overloading is **one method name handling different kinds of inputs**. In languages like Java you'd write several versions; in Python you write one flexible method that adapts.

## 3. Why It Is Used

- To provide a single, flexible API for varied inputs.
- To handle different argument counts/types gracefully.
- To dispatch behavior based on argument type.

## 4. Key Points

- Python keeps only the **last** definition of a method name.
- Emulate with default args, `*args`/`**kwargs`, or type checks.
- `functools.singledispatch` dispatches by first arg's type.
- `typing.overload` provides type hints (not runtime behavior).
- Different from overriding (which is across classes).

## 5. Syntax

```python
def area(self, x, y=None):
    if y is None:
        return x * x          # square
    return x * y              # rectangle
```

## 6. Example

```python
from functools import singledispatchmethod

class Calculator:
    def add(self, *args):
        return sum(args)               # variable arity

    @singledispatchmethod
    def process(self, value):
        raise NotImplementedError

    @process.register
    def _(self, value: int):
        return value * 2

    @process.register
    def _(self, value: str):
        return value.upper()

c = Calculator()
print(c.add(1, 2, 3))     # 6
print(c.process(5))       # 10
print(c.process("hi"))    # HI
```

## 7. Real World Use Case

- An `add()` accepting any number of operands.
- Serialization functions handling multiple types.
- APIs accepting flexible argument forms.

## 8. Interview Questions

1. **Q:** Does Python support method overloading? **A:** Not natively; the last definition wins. It's emulated.
2. **Q:** How to emulate it? **A:** Default args, `*args`/`**kwargs`, type checks, or `singledispatch`.
3. **Q:** What is `functools.singledispatch`? **A:** A decorator that dispatches based on the first argument's type.
4. **Q:** Overloading vs overriding? **A:** Overloading = same name, different params (one class); overriding = redefining in a subclass.
5. **Q:** What does `typing.overload` do? **A:** Provides multiple type signatures for type checkers (no runtime effect).

## 9. Common Mistakes

- Defining two same-named methods expecting both to coexist.
- Overcomplicating with type checks instead of `singledispatch`.
- Confusing overloading with overriding.
- Assuming `typing.overload` changes runtime behavior.

## 10. Advanced Notes

- `singledispatch` (functions) / `singledispatchmethod` (methods).
- Multiple dispatch libraries: `multipledispatch`, `plum`.
- `typing.overload` + a single implementation documents APIs.
- Default/keyword args are the simplest, most Pythonic approach.

---

**Topic 09 of 12** in [Python OOP](./README.md) · Follow topics in order.

[← 08 — Method Overriding](./08-method-overriding.md) · [📚 All topics](./README.md) · [10 — Static Methods →](./10-static-methods.md)

[⬅️ Back to Python OOP](./README.md)
