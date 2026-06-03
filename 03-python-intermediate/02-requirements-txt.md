# 02 — requirements.txt

> Declaring project dependencies.

> **Learning path:** Topic **2 of 15** · **Previous:** [01 — Virtual Environment](./01-virtual-environment.md) · **Next:** [03 — JSON Handling](./03-json-handling.md)

## Difficulty Level

- **Intermediate**

## 1. Basic Definition

`requirements.txt` is a plain-text file listing a project's Python package dependencies (and optionally pinned versions) that `pip` can install in one command.

## 2. Simple Explanation

It's a **shopping list of packages** your project needs. Anyone can run one command to install exactly the same tools you used.

## 3. Why It Is Used

- To reproduce the same environment across machines and CI.
- To document dependencies in one place.
- To pin versions for stability.

## 4. Key Points

- Generate with `pip freeze > requirements.txt`.
- Install with `pip install -r requirements.txt`.
- Version specifiers: `==` exact, `>=` minimum, `~=` compatible.
- Separate dev deps (`requirements-dev.txt`) from prod.
- Modern alternative: `pyproject.toml` with lockfiles.

## 5. Syntax

```text
requests==2.31.0
django>=5.0,<6.0
pandas~=2.2
pytest        # any version
```

## 6. Example

```bash
# Save current environment
pip freeze > requirements.txt

# Recreate it elsewhere
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

## 7. Real World Use Case

- Onboarding a teammate: clone repo, install requirements, run.
- Docker images install dependencies from it.
- Reproducible CI builds.

## 8. Interview Questions

1. **Q:** How to install all dependencies? **A:** `pip install -r requirements.txt`.
2. **Q:** `==` vs `>=` vs `~=`? **A:** Exact, minimum, and compatible-release pinning respectively.
3. **Q:** Why pin versions? **A:** To avoid breakage from unexpected upstream changes.
4. **Q:** Difference from `pyproject.toml`? **A:** `pyproject.toml` is the modern standard with build metadata and lockfile tooling.
5. **Q:** How to separate dev dependencies? **A:** Use a separate `requirements-dev.txt` or extras in `pyproject.toml`.

## 9. Common Mistakes

- Not pinning versions, causing "works on my machine".
- Committing `pip freeze` with unrelated globally-installed packages.
- Forgetting to update it after adding a dependency.
- Mixing dev and prod dependencies.

## 10. Advanced Notes

- `pip-tools` compiles `requirements.in` → pinned `requirements.txt`.
- Hashes (`--require-hashes`) add supply-chain security.
- Lockfiles (`poetry.lock`, `uv.lock`) capture the full dependency tree.
- Constraint files (`-c`) limit versions without installing.

---

**Topic 02 of 15** in [Python Intermediate](./README.md) · Follow topics in order.

[← 01 — Virtual Environment](./01-virtual-environment.md) · [📚 All topics](./README.md) · [03 — JSON Handling →](./03-json-handling.md)

[⬅️ Back to Python Intermediate](./README.md)
