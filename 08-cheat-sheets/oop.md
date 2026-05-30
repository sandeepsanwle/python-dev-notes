# 🧱 OOP Cheat Sheet

## Class & Object
```python
class Dog:
    species = "Canis"            # class attribute
    def __init__(self, name):    # constructor
        self.name = name         # instance attribute
    def bark(self):
        return f"{self.name}: Woof"

d = Dog("Rex")
d.bark()
```

## Inheritance
```python
class Animal:
    def speak(self): return "..."

class Cat(Animal):
    def speak(self):
        return "Meow " + super().speak()
```

## Method Types
```python
class C:
    def instance_method(self): ...      # needs object
    @classmethod
    def class_method(cls): ...          # gets class
    @staticmethod
    def static_method(): ...            # gets nothing
    @property
    def value(self): return self._v     # getter
```

## Encapsulation
```python
self._protected   # convention: internal
self.__private    # name-mangled -> _Class__private
```

## Abstraction
```python
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self): ...
```

## Dunder Methods
```python
__init__   __new__    __str__    __repr__
__eq__     __hash__   __len__    __call__
__getitem__ __iter__  __next__   __enter__ __exit__
__add__    __lt__     __contains__
```

## Four Pillars
| Pillar | Meaning |
| --- | --- |
| Encapsulation | Bundle data + hide internals |
| Abstraction | Hide complexity, expose essentials |
| Inheritance | Reuse via parent-child |
| Polymorphism | One interface, many forms |

## SOLID
| Letter | Principle |
| --- | --- |
| S | Single Responsibility |
| O | Open/Closed |
| L | Liskov Substitution |
| I | Interface Segregation |
| D | Dependency Inversion |

## Dataclass
```python
from dataclasses import dataclass, field
@dataclass
class Point:
    x: int
    y: int = 0
    tags: list = field(default_factory=list)
```

---

[⬅️ Back to Cheat Sheets](./README.md)
