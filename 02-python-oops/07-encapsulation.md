# 07 — Encapsulation

> Bundling data with the methods that protect it.

> **Learning path:** Topic **7 of 12** · **Previous:** [06 — Abstraction](./06-abstraction.md) · **Next:** [08 — Method Overriding](./08-method-overriding.md)

## Difficulty Level

- **Intermediate**

## 1. Basic Definition

**Encapsulation** is the bundling of data and methods within a class while restricting direct access to internal state, exposing controlled interfaces instead. It protects an object's integrity.

## 2. Simple Explanation

Encapsulation is like a **medicine capsule** — the contents are wrapped and protected. You interact through a safe surface (methods) rather than poking at the internals directly.

## 3. Why It Is Used

- To protect internal state from invalid changes.
- To control how data is accessed/modified.
- To hide implementation, enabling safe refactoring.

## 4. Key Points

- Conventions: `_protected` (internal), `__private` (name-mangled).
- Python has no true private; it relies on convention.
- `__name` triggers name mangling to `_ClassName__name`.
- Use `@property` for controlled getters/setters.
- Encapsulation supports validation and invariants.

## 5. Syntax

```python
class C:
    def __init__(self):
        self._internal = 0      # convention: don't touch
        self.__private = 1      # name-mangled

    @property
    def value(self):
        return self._internal
```

## 6. Example

```python
class Account:
    def __init__(self, balance):
        self.__balance = balance      # private-ish

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.__balance += amount

acc = Account(100)
acc.deposit(50)
print(acc.balance)        # 150
# acc.__balance           # AttributeError (name-mangled)
```

## 7. Real World Use Case

- Protecting a bank balance from negative/invalid updates.
- Validating attribute values via property setters.
- Hiding internal caches/connections.

## 8. Interview Questions

1. **Q:** What is encapsulation? **A:** Bundling data + methods and restricting direct access to internal state.
2. **Q:** Does Python have private members? **A:** Not strictly; `__name` is name-mangled by convention.
3. **Q:** What is `@property`? **A:** A descriptor enabling controlled getter/setter access like an attribute.
4. **Q:** `_x` vs `__x`? **A:** `_x` signals "internal"; `__x` triggers name mangling.
5. **Q:** Encapsulation vs abstraction? **A:** Encapsulation hides state; abstraction hides complexity/implementation.

## 9. Common Mistakes

- Assuming `__x` is truly private (it's accessible via mangled name).
- Writing trivial getters/setters where direct attributes suffice.
- Exposing mutable internals directly (return copies if needed).
- Overusing private to the point of inflexibility.

## 10. Advanced Notes

- `@property` + setter/deleter for full control.
- Name mangling helps avoid attribute clashes in inheritance.
- `__slots__` can complement encapsulation and save memory.
- Pythonic style: expose attributes, add properties only when needed.

---

**Topic 07 of 12** in [Python OOP](./README.md) · Follow topics in order.

[← 06 — Abstraction](./06-abstraction.md) · [📚 All topics](./README.md) · [08 — Method Overriding →](./08-method-overriding.md)

[⬅️ Back to Python OOP](./README.md)
