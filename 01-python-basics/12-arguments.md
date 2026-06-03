# 12 — Arguments

> How values are passed into functions.

> **Learning path:** Topic **12 of 21** · **Previous:** [11 — Functions](./11-functions.md) · **Next:** [13 — Scope](./13-scope.md)

## Difficulty Level

- **Beginner**

## 1. Basic Definition

**Arguments** are the values passed to a function's parameters. Python supports positional, keyword, default, variable-length (`*args`), and keyword variable-length (`**kwargs`) arguments.

## 2. Simple Explanation

Arguments are the **ingredients you hand to a recipe**. Some are required in order (positional), some you name explicitly (keyword), and some recipes accept "any number of extras" (`*args`/`**kwargs`).

## 3. Why It Is Used

- To make functions flexible and configurable.
- To support optional behavior via defaults.
- To accept a variable number of inputs.

## 4. Key Points

- **Positional**: matched by order.
- **Keyword**: matched by name (`func(x=1)`).
- **Default**: fallback value if omitted.
- `*args`: collects extra positionals into a tuple.
- `**kwargs`: collects extra keywords into a dict.
- Order in definition: positional, `*args`, keyword-only, `**kwargs`.

## 5. Syntax

```python
def func(pos, default=10, *args, kw_only, **kwargs):
    ...
```

## 6. Example

```python
def order(item, qty=1, *extras, **options):
    print(item, qty, extras, options)

order("coffee")                       # coffee 1 () {}
order("tea", 2, "sugar", "milk")      # tea 2 ('sugar','milk') {}
order("juice", size="large")          # juice 1 () {'size':'large'}

# Unpacking arguments
nums = [1, 2, 3]
print(sum(nums))
data = {"item": "cake", "qty": 3}
order(**data)                          # cake 3 () {}
```

## 7. Real World Use Case

- A logging function accepting `*args` to format messages.
- API wrappers forwarding `**kwargs` to an underlying client.
- Config functions with sensible defaults.

## 8. Interview Questions

1. **Q:** `*args` vs `**kwargs`? **A:** `*args` collects extra positional args (tuple); `**kwargs` collects extra keyword args (dict).
2. **Q:** Why avoid mutable default arguments? **A:** They are created once and shared across calls, causing surprising state.
3. **Q:** What are keyword-only arguments? **A:** Params after `*` that must be passed by name.
4. **Q:** How to unpack a list into args? **A:** `func(*my_list)`; dict via `func(**my_dict)`.
5. **Q:** Can you mix positional and keyword args? **A:** Yes, but positional must come before keyword in the call.

## 9. Common Mistakes

- `def f(x=[])` — mutable default; use `x=None` then `x = x or []`.
- Passing positional args after keyword args in a call.
- Forgetting that `*args` is a tuple, `**kwargs` a dict.
- Wrong parameter order in the definition.

## 10. Advanced Notes

- Positional-only params via `/`: `def f(a, b, /):`.
- Keyword-only enforced via `*`: `def f(*, key):`.
- `functools.partial` pre-binds arguments.
- Argument unpacking enables flexible forwarding/wrapping.

---

**Topic 12 of 21** in [Python Basics](./README.md) · Follow topics in order.

[← 11 — Functions](./11-functions.md) · [📚 All topics](./README.md) · [13 — Scope →](./13-scope.md)

[⬅️ Back to Python Basics](./README.md)
