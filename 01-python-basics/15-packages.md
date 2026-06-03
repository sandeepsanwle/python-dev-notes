# 15 — Packages

> Directories of modules organized together.

> **Learning path:** Topic **15 of 21** · **Previous:** [14 — Modules](./14-modules.md) · **Next:** [16 — File Handling](./16-file-handling.md)

## Difficulty Level

- **Beginner**

## 1. Basic Definition

A **package** is a directory containing multiple modules and (optionally) an `__init__.py` file, allowing modules to be organized into a hierarchical namespace.

## 2. Simple Explanation

If a module is a toolbox file, a **package is a cabinet of toolboxes** — folders that group related modules so big projects stay organized.

## 3. Why It Is Used

- To structure large codebases into logical sub-packages.
- To distribute libraries via PyPI (`pip install`).
- To namespace related functionality (`os.path`, `urllib.request`).

## 4. Key Points

- `__init__.py` marks a directory as a package (optional for namespace packages in 3.3+).
- Import sub-modules with dotted paths: `from package.module import func`.
- `pip` installs third-party packages from PyPI.
- A `pyproject.toml` (or `setup.py`) defines a distributable package.
- Use virtual environments to isolate package versions.

## 5. Syntax

```text
mypackage/
├── __init__.py
├── core.py
└── utils/
    ├── __init__.py
    └── helpers.py
```

```python
from mypackage.core import main
from mypackage.utils.helpers import clean
```

## 6. Example

```python
# Installing and using a third-party package
# $ pip install requests

import requests
resp = requests.get("https://api.github.com")
print(resp.status_code)   # 200
```

## 7. Real World Use Case

- A Django/Flask project organized into app packages.
- Publishing your own library to PyPI.
- Grouping `auth/`, `payments/`, `notifications/` modules.

## 8. Interview Questions

1. **Q:** Module vs package? **A:** Module is a single file; package is a directory of modules.
2. **Q:** Purpose of `__init__.py`? **A:** Marks a package and can run init code / define `__all__`.
3. **Q:** How do you install third-party packages? **A:** `pip install package_name`.
4. **Q:** What is a namespace package? **A:** A package without `__init__.py` that can span multiple directories (3.3+).
5. **Q:** Absolute vs relative imports? **A:** Absolute uses the full path; relative uses dots (`from . import x`).

## 9. Common Mistakes

- Missing `__init__.py` causing import errors (in older setups).
- Installing packages globally instead of in a virtual environment.
- Relative import errors when running a module directly.
- Version conflicts between dependencies.

## 10. Advanced Notes

- `pyproject.toml` is the modern standard for packaging.
- Editable installs: `pip install -e .` for local development.
- `__init__.py` can expose a clean public API.
- Tools: `build`, `twine`, `poetry`, `hatch`, `uv` for packaging/distribution.

---

**Topic 15 of 21** in [Python Basics](./README.md) · Follow topics in order.

[← 14 — Modules](./14-modules.md) · [📚 All topics](./README.md) · [16 — File Handling →](./16-file-handling.md)

[⬅️ Back to Python Basics](./README.md)
