# 05 — Polymorphism

> One interface, many implementations.

> **Learning path:** Topic **5 of 12** · **Previous:** [04 — Inheritance](./04-inheritance.md) · **Next:** [06 — Abstraction](./06-abstraction.md)

## Difficulty Level

- **Intermediate**

## 1. Basic Definition

**Polymorphism** is the ability of different classes to be treated through a common interface, where the same method call produces behavior appropriate to the object's actual type.

## 2. Simple Explanation

Polymorphism means **"many forms"**: a single command like `.speak()` works on a dog, cat, or cow — each responds in its own way. You don't care about the exact type, just that it responds.

## 3. Why It Is Used

- To write flexible, generic code that works with many types.
- To replace type-checking conditionals with uniform calls.
- To support extensibility (add new types without changing callers).

## 4. Key Points

- Achieved via method overriding and duck typing.
- "Duck typing": if it walks/quacks like a duck, treat it as one.
- The same operator/function can work on different types.
- Python relies on duck typing rather than strict interfaces.
- Enables the Open/Closed Principle.

## 5. Syntax

```python
def make_it_speak(animal):
    return animal.speak()    # works for any object with speak()
```

## 6. Example

```python
class Dog:
    def speak(self): return "Woof"
class Cat:
    def speak(self): return "Meow"
class Duck:
    def speak(self): return "Quack"

def announce(animal):
    print(animal.speak())

for a in (Dog(), Cat(), Duck()):
    announce(a)              # Woof / Meow / Quack

# Built-in polymorphism: len works on many types
print(len("abc"), len([1,2]), len({1,2,3}))   # 3 2 3
```

## 7. Real World Use Case

- A payment processor calling `.charge()` on any gateway.
- Serializers handling different data types uniformly.
- Plugin systems with a common interface.

## 8. Interview Questions

1. **Q:** What is polymorphism? **A:** Same interface, different behavior depending on the object's type.
2. **Q:** What is duck typing? **A:** Using an object based on behavior/methods rather than its explicit type.
3. **Q:** Types of polymorphism? **A:** Overriding (runtime) and ad-hoc/operator overloading.
4. **Q:** How does Python support it without interfaces? **A:** Through duck typing and Protocols.
5. **Q:** Example of built-in polymorphism? **A:** `len()`, `+`, and `for` work across many types.

## 9. Common Mistakes

- Using `isinstance` chains instead of polymorphic methods.
- Inconsistent method signatures across implementations.
- Assuming strict interfaces (Python is duck-typed).
- Breaking the contract subclasses are expected to honor.

## 10. Advanced Notes

- `typing.Protocol` formalizes structural typing.
- Operator overloading via dunders implements ad-hoc polymorphism.
- `functools.singledispatch` enables type-based function dispatch.
- ABCs can enforce a common interface when needed.

---

**Topic 05 of 12** in [Python OOP](./README.md) · Follow topics in order.

[← 04 — Inheritance](./04-inheritance.md) · [📚 All topics](./README.md) · [06 — Abstraction →](./06-abstraction.md)

[⬅️ Back to Python OOP](./README.md)
