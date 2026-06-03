# 01 — Virtual Environment

> Isolated Python environments per project.

> **Learning path:** Topic **1 of 15** · **Previous:** None (start here) · **Next:** [02 — requirements.txt](./02-requirements-txt.md)

## Difficulty Level

- **Intermediate**

## 1. Basic Definition

A **virtual environment** is an isolated directory containing a specific Python interpreter and its own installed packages, separate from the system-wide installation.

## 2. Simple Explanation

It's a **separate sandbox per project**, so Project A using Django 3 won't clash with Project B using Django 5. Each project gets its own clean toolbox.

## 3. Why It Is Used

- To avoid dependency conflicts between projects.
- To reproduce environments reliably.
- To keep the global Python installation clean.

## 4. Key Points

- Create with `python -m venv .venv`.
- Activate (Win: `.venv\Scripts\activate`, Unix: `source .venv/bin/activate`).
- Deactivate with `deactivate`.
- Tools: `venv` (built-in), `virtualenv`, `conda`, `poetry`, `pipenv`, `uv`.
- Never commit the venv folder — add it to `.gitignore`.

## 5. Syntax

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
pip install requests
deactivate
```

## 6. Example

```bash
# Create and use an isolated environment
python -m venv .venv
source .venv/bin/activate        # (Windows: .venv\Scripts\activate)
pip install django==5.0
pip freeze > requirements.txt
python -c "import django; print(django.get_version())"
deactivate
```

## 7. Real World Use Case

- Every professional project uses one to pin dependencies.
- CI/CD pipelines create fresh venvs for reproducible builds.
- Working on multiple client projects with different stacks.

## 8. Interview Questions

1. **Q:** Why use a virtual environment? **A:** To isolate per-project dependencies and avoid version conflicts.
2. **Q:** How to create one? **A:** `python -m venv .venv`.
3. **Q:** Should you commit the venv? **A:** No — commit `requirements.txt`/`pyproject.toml` instead.
4. **Q:** venv vs conda? **A:** `venv` is lightweight and Python-only; conda manages non-Python deps too.
5. **Q:** How to replicate an environment? **A:** `pip install -r requirements.txt` inside a fresh venv.

## 9. Common Mistakes

- Forgetting to activate before installing.
- Committing the venv to git.
- Installing packages globally by mistake.
- Mismatched Python versions between dev and prod.

## 10. Advanced Notes

- `uv` and `poetry` offer faster, lockfile-based workflows.
- `python -m venv --system-site-packages` shares global packages (rarely advised).
- Containers (Docker) provide stronger isolation for deployment.
- Use `pip-tools` or lockfiles for deterministic dependency resolution.

---

**Topic 01 of 15** in [Python Intermediate](./README.md) · Follow topics in order.

[📚 All topics](./README.md) · [02 — requirements.txt →](./02-requirements-txt.md)

[⬅️ Back to Python Intermediate](./README.md)
