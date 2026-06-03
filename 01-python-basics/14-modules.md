# 14 — Modules

> Reusable files of Python code.

> **Learning path:** Topic **14 of 21** · **Previous:** [13 — Scope](./13-scope.md) · **Next:** [15 — Packages](./15-packages.md)

## Difficulty Level

- **Beginner**

## 1. Basic Definition

A **module** is a single `.py` file containing Python definitions (functions, classes, variables) that can be imported and reused in other files.

## 2. Simple Explanation

A module is a **toolbox file**. Instead of putting everything in one giant script, you split code into files and `import` the tools you need.

## 3. Why It Is Used

- To organize code into logical, reusable units.
- To share functionality across multiple scripts.
- To leverage the standard library and third-party packages.

## 4. Key Points

- Import with `import module`, `from module import name`, or aliases (`import numpy as np`).
- `__name__ == "__main__"` distinguishes "run directly" vs "imported".
- Python caches imported modules (`sys.modules`).
- The standard library ships hundreds of modules (`os`, `sys`, `math`, `json`, `datetime`).
- Avoid `from module import *` (pollutes namespace).

## 5. Syntax

```python
import math
from math import sqrt, pi
import numpy as np

if __name__ == "__main__":
    main()
```

## 6. Example

```python
# file: helpers.py
def add(a, b):
    return a + b

# file: main.py
import helpers
from helpers import add

print(helpers.add(2, 3))   # 5
print(add(10, 20))         # 30

import math
print(math.sqrt(16))       # 4.0
```

## 7. Real World Use Case

- Splitting `models.py`, `views.py`, `utils.py` in a project.
- Using `datetime` for timestamps, `json` for serialization.
- Importing shared helper functions across scripts.

## 8. Interview Questions

1. **Q:** What is `if __name__ == "__main__"`? **A:** Code under it runs only when the file is executed directly, not when imported.
2. **Q:** `import x` vs `from x import y`? **A:** First imports the whole module; second imports specific names into the namespace.
3. **Q:** Are modules cached? **A:** Yes, in `sys.modules`; re-imports reuse the cached object.
4. **Q:** Why avoid `import *`? **A:** It pollutes the namespace and hides where names come from.
5. **Q:** How does Python find modules? **A:** It searches `sys.path` (cwd, env paths, site-packages).

## 9. Common Mistakes

- Naming a file the same as a stdlib module (`random.py`) → shadowing.
- Circular imports between modules.
- Heavy work at import time (slows startup).
- Relative vs absolute import confusion.

## 10. Advanced Notes

- Use `importlib` for dynamic/lazy imports and reloads.
- Module-level code runs once on first import.
- `__all__` controls what `import *` exposes.
- Namespace packages allow splitting a package across directories.

---

**Topic 14 of 21** in [Python Basics](./README.md) · Follow topics in order.

[← 13 — Scope](./13-scope.md) · [📚 All topics](./README.md) · [15 — Packages →](./15-packages.md)

[⬅️ Back to Python Basics](./README.md)
