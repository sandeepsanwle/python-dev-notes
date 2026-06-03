# 08 — Regex

> Pattern matching for text.

> **Learning path:** Topic **8 of 15** · **Previous:** [07 — Context Managers](./07-context-managers.md) · **Next:** [09 — Logging](./09-logging.md)

## Difficulty Level

- **Intermediate**

## 1. Basic Definition

**Regular expressions (regex)** are pattern-matching expressions used to search, match, and manipulate text, available in Python via the built-in `re` module.

## 2. Simple Explanation

Regex is a **search pattern mini-language** — instead of searching for an exact word, you describe a shape ("any 10-digit number", "an email-like string") and let Python find matches.

## 3. Why It Is Used

- To validate input formats (emails, phone numbers).
- To extract data from unstructured text.
- To search and replace complex patterns.

## 4. Key Points

- Core functions: `search`, `match`, `findall`, `finditer`, `sub`, `split`.
- Use raw strings `r"..."` for patterns.
- Metacharacters: `. ^ $ * + ? {} [] () | \`.
- Groups `()` capture; `(?:...)` is non-capturing.
- Compile reused patterns with `re.compile`.

## 5. Syntax

```python
import re
re.search(pattern, text)     # first match anywhere
re.findall(pattern, text)    # all matches
re.sub(pattern, repl, text)  # replace
```

## 6. Example

```python
import re

text = "Contact: sam@mail.com, ana@work.org"
emails = re.findall(r"[\w.]+@[\w.]+", text)
print(emails)        # ['sam@mail.com', 'ana@work.org']

# Validate a phone number
pattern = re.compile(r"^\d{3}-\d{3}-\d{4}$")
print(bool(pattern.match("123-456-7890")))   # True

# Capture groups
m = re.search(r"(\d{4})-(\d{2})-(\d{2})", "Date: 2024-01-15")
print(m.group(1), m.group(2))   # 2024 01
```

## 7. Real World Use Case

- Validating form fields (email, password rules).
- Parsing log files for error patterns.
- Cleaning/normalizing scraped text.

## 8. Interview Questions

1. **Q:** `match` vs `search`? **A:** `match` anchors at the start; `search` scans anywhere.
2. **Q:** Why use raw strings? **A:** To avoid Python escaping backslashes meant for regex.
3. **Q:** What does `re.compile` do? **A:** Precompiles a pattern for reuse/performance.
4. **Q:** Greedy vs non-greedy? **A:** `*`/`+` are greedy; add `?` (`*?`) for minimal matches.
5. **Q:** What is a capture group? **A:** Parentheses that extract a sub-match via `.group(n)`.

## 9. Common Mistakes

- Forgetting raw strings, causing escape bugs.
- Catastrophic backtracking with nested quantifiers.
- Using regex for parsing HTML (use a parser instead).
- Confusing `findall` group behavior with capture groups.

## 10. Advanced Notes

- Named groups: `(?P<year>\d{4})`, access via `m.group("year")`.
- Lookahead `(?=...)` / lookbehind `(?<=...)` for assertions.
- Flags: `re.IGNORECASE`, `re.MULTILINE`, `re.DOTALL`.
- The `regex` third-party module supports advanced features.

---

**Topic 08 of 15** in [Python Intermediate](./README.md) · Follow topics in order.

[← 07 — Context Managers](./07-context-managers.md) · [📚 All topics](./README.md) · [09 — Logging →](./09-logging.md)

[⬅️ Back to Python Intermediate](./README.md)
