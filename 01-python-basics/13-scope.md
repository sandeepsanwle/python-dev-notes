# 13 — Scope

> Where a variable is visible and accessible.

> **Learning path:** Topic **13 of 21** · **Previous:** [12 — Arguments](./12-arguments.md) · **Next:** [14 — Modules](./14-modules.md)

## Difficulty Level

- **Beginner**

## 1. Basic Definition

**Scope** defines the region of a program where a name is accessible. Python resolves names using the **LEGB** rule: Local → Enclosing → Global → Built-in.

## 2. Simple Explanation

Scope is **who can see a variable**. A variable created inside a function is private to it (local), while one created at the top of a file can be seen everywhere (global).

## 3. Why It Is Used

- To prevent name collisions and accidental modifications.
- To encapsulate logic and protect data.
- To control variable lifetime.

## 4. Key Points

- **LEGB** resolution order.
- `global` declares a name refers to the module-level variable.
- `nonlocal` refers to a variable in the nearest enclosing (non-global) scope.
- Assigning inside a function creates a local unless declared otherwise.
- Functions create new scopes; `if`/`for` blocks do not.

## 5. Syntax

```python
x = "global"

def outer():
    y = "enclosing"
    def inner():
        nonlocal y
        global x
        ...
```

## 6. Example

```python
count = 0                 # global

def increment():
    global count
    count += 1

increment()
print(count)              # 1

def outer():
    msg = "hi"
    def inner():
        nonlocal msg
        msg = "bye"
    inner()
    return msg

print(outer())            # bye
```

## 7. Real World Use Case

- A module-level configuration constant read by many functions.
- A counter shared via `nonlocal` in a closure.
- Avoiding global state to keep functions pure and testable.

## 8. Interview Questions

1. **Q:** What is the LEGB rule? **A:** Name lookup order: Local, Enclosing, Global, Built-in.
2. **Q:** `global` vs `nonlocal`? **A:** `global` binds to module scope; `nonlocal` binds to the nearest enclosing function scope.
3. **Q:** Does an `if` block create a scope? **A:** No — only functions, classes, comprehensions, and modules.
4. **Q:** What happens if you assign to a global without `global`? **A:** You create a new local, possibly causing `UnboundLocalError`.
5. **Q:** Why avoid globals? **A:** They cause hidden coupling and make testing/debugging harder.

## 9. Common Mistakes

- `UnboundLocalError` from assigning to a name used as global.
- Overusing `global` instead of returning values.
- Expecting comprehension variables to leak (they don't, in Py3).
- Shadowing built-ins (`list`, `dict`, `str`).

## 10. Advanced Notes

- Comprehensions have their own scope (variables don't leak).
- Closures capture variables by reference, not value (late binding).
- `globals()` and `locals()` expose namespace dicts.
- Class bodies have a special scope that nested functions can't access directly.

---

**Topic 13 of 21** in [Python Basics](./README.md) · Follow topics in order.

[← 12 — Arguments](./12-arguments.md) · [📚 All topics](./README.md) · [14 — Modules →](./14-modules.md)

[⬅️ Back to Python Basics](./README.md)
