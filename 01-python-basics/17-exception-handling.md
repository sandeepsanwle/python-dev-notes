# 17 — Exception Handling

> Gracefully managing runtime errors.

> **Learning path:** Topic **17 of 21** · **Previous:** [16 — File Handling](./16-file-handling.md) · **Next:** [18 — List Comprehension](./18-list-comprehension.md)

## Difficulty Level

- **Beginner**

## 1. Basic Definition

**Exception handling** is the mechanism for responding to runtime errors using `try`/`except`/`else`/`finally`, preventing crashes and enabling recovery.

## 2. Simple Explanation

It's a **safety net**: "TRY to do this; if it fails (EXCEPT), do something sensible instead of crashing." It keeps your program running through unexpected problems.

## 3. Why It Is Used

- To handle errors gracefully (missing files, bad input, network issues).
- To clean up resources reliably (`finally`).
- To give meaningful error messages instead of crashes.

## 4. Key Points

- `try` wraps risky code; `except` catches specific exceptions.
- `else` runs if no exception; `finally` always runs.
- Catch specific exceptions, not bare `except:`.
- `raise` throws an exception; create custom ones by subclassing `Exception`.
- Exceptions are objects with messages and tracebacks.

## 5. Syntax

```python
try:
    risky()
except ValueError as e:
    handle(e)
except (TypeError, KeyError):
    ...
else:
    on_success()
finally:
    cleanup()
```

## 6. Example

```python
def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        return "Cannot divide by zero"
    else:
        return result
    finally:
        print("Done")

print(safe_divide(10, 2))   # Done / 5.0
print(safe_divide(10, 0))   # Done / Cannot divide by zero

# Custom exception
class InsufficientFunds(Exception):
    pass

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFunds("Not enough money")
    return balance - amount
```

## 7. Real World Use Case

- Retrying a failed API call.
- Validating user input and returning friendly errors.
- Ensuring a database connection closes via `finally`.

## 8. Interview Questions

1. **Q:** `except` vs `finally`? **A:** `except` handles errors; `finally` always runs (cleanup), error or not.
2. **Q:** When does `else` run? **A:** Only when the `try` block raises no exception.
3. **Q:** Why avoid bare `except:`? **A:** It catches everything (including `KeyboardInterrupt`), hiding bugs.
4. **Q:** How to create a custom exception? **A:** Subclass `Exception`.
5. **Q:** Difference between `raise` and `raise from`? **A:** `raise from` chains exceptions, preserving the original cause.

## 9. Common Mistakes

- Catching `Exception` too broadly and silencing errors.
- Using exceptions for normal control flow excessively.
- Forgetting cleanup (use `finally` or `with`).
- Swallowing exceptions with empty `except: pass`.

## 10. Advanced Notes

- Exception hierarchy: most inherit from `Exception`; system exits from `BaseException`.
- `contextlib.suppress` cleanly ignores specific exceptions.
- Exception groups and `except*` (3.11+) for concurrent errors.
- Logging tracebacks via `logging.exception()` aids debugging.

---

**Topic 17 of 21** in [Python Basics](./README.md) · Follow topics in order.

[← 16 — File Handling](./16-file-handling.md) · [📚 All topics](./README.md) · [18 — List Comprehension →](./18-list-comprehension.md)

[⬅️ Back to Python Basics](./README.md)
