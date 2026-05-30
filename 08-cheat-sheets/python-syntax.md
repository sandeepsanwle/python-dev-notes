# 🐍 Python Syntax Cheat Sheet

## Variables & Types
```python
x = 5                 # int
y = 3.14              # float
s = "text"            # str
flag = True           # bool
n = None              # NoneType
a, b = 1, 2           # multiple assignment
```

## Strings
```python
s.upper(); s.lower(); s.strip(); s.title()
s.split(","); ",".join(lst)
s.replace("a", "b"); s.startswith("x")
f"{name} is {age}"           # f-string
s[::-1]                      # reverse
s[1:4]                       # slice
f"{val:.2f}"; f"{n:,}"       # format
```

## Collections
```python
lst = [1, 2, 3]              # list (mutable)
tup = (1, 2, 3)              # tuple (immutable)
st = {1, 2, 3}               # set (unique)
d  = {"k": "v"}              # dict

lst.append(4); lst.pop(); lst.sort()
d.get("k", default); d.items(); d.keys()
st.add(5); st & st2; st | st2
```

## Control Flow
```python
if x > 0:
    ...
elif x == 0:
    ...
else:
    ...

for i in range(5): ...
for i, v in enumerate(lst): ...
for a, b in zip(l1, l2): ...
while cond: ...
break; continue
val = a if cond else b       # ternary
```

## Functions
```python
def f(a, b=0, *args, **kwargs):
    return a + b

lambda x: x * 2
```

## Comprehensions
```python
[x*2 for x in lst if x > 0]      # list
{k: v for k, v in pairs}         # dict
{x for x in lst}                 # set
(x for x in lst)                 # generator
```

## Files & Exceptions
```python
with open("f.txt", encoding="utf-8") as f:
    data = f.read()

try:
    ...
except ValueError as e:
    ...
else:
    ...
finally:
    ...
```

## Useful Built-ins
```python
len, sum, min, max, sorted, reversed
map, filter, any, all, abs, round
type, isinstance, range, enumerate, zip
```

## Common Modules
```python
import os, sys, math, random, json, re
from datetime import datetime
from collections import Counter, defaultdict, deque
from itertools import chain, combinations, product
from functools import lru_cache, reduce, wraps
```

---

[⬅️ Back to Cheat Sheets](./README.md)
