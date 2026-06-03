# 09 — Logging

> Recording what your program does.

> **Learning path:** Topic **9 of 15** · **Previous:** [08 — Regex](./08-regex.md) · **Next:** [10 — API Calls](./10-api-calls.md)

## Difficulty Level

- **Intermediate**

## 1. Basic Definition

**Logging** is the practice of recording events during program execution using Python's built-in `logging` module, with configurable levels, formats, and output destinations (handlers).

## 2. Simple Explanation

Logging is your program's **diary**. Instead of scattering `print()` everywhere, you record structured messages you can filter by importance and send to files, the console, or monitoring systems.

## 3. Why It Is Used

- To debug and monitor applications in production.
- To track errors with context and timestamps.
- To control verbosity without changing code.

## 4. Key Points

- Levels: `DEBUG < INFO < WARNING < ERROR < CRITICAL`.
- Use `logging.getLogger(__name__)` per module.
- Handlers route logs (console, file, network); formatters shape them.
- Never use `print` for real apps — logging is configurable.
- `logger.exception()` logs the traceback inside `except`.

## 5. Syntax

```python
import logging
logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)
logger.info("message")
```

## 6. Example

```python
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("app")

logger.debug("Starting up")
logger.info("User logged in")
logger.warning("Disk almost full")

try:
    1 / 0
except ZeroDivisionError:
    logger.exception("Math error occurred")   # includes traceback
```

## 7. Real World Use Case

- Tracking requests and errors in a web server.
- Audit logs for security events.
- Feeding logs into ELK/Datadog/CloudWatch.

## 8. Interview Questions

1. **Q:** Why use logging over print? **A:** Levels, formatting, multiple destinations, and runtime configurability.
2. **Q:** What are logging levels? **A:** DEBUG, INFO, WARNING, ERROR, CRITICAL.
3. **Q:** Difference between `logger.error` and `logger.exception`? **A:** `exception` adds the traceback (use inside `except`).
4. **Q:** Why `getLogger(__name__)`? **A:** Creates a hierarchical, per-module logger.
5. **Q:** Handler vs formatter? **A:** Handler decides where logs go; formatter decides how they look.

## 9. Common Mistakes

- Using `print` for production logging.
- Calling `basicConfig` multiple times (only first wins).
- Logging sensitive data (passwords, tokens).
- Misconfigured levels hiding important messages.

## 10. Advanced Notes

- `dictConfig`/`fileConfig` for declarative setup.
- `RotatingFileHandler` / `TimedRotatingFileHandler` manage log size.
- Structured/JSON logging aids machine parsing.
- Propagation and logger hierarchy control message flow.

---

**Topic 09 of 15** in [Python Intermediate](./README.md) · Follow topics in order.

[← 08 — Regex](./08-regex.md) · [📚 All topics](./README.md) · [10 — API Calls →](./10-api-calls.md)

[⬅️ Back to Python Intermediate](./README.md)
