# 03 — JSON Handling

> Reading and writing JSON data.

> **Learning path:** Topic **3 of 15** · **Previous:** [02 — requirements.txt](./02-requirements-txt.md) · **Next:** [04 — CSV Handling](./04-csv-handling.md)

## Difficulty Level

- **Intermediate**

## 1. Basic Definition

**JSON handling** uses Python's built-in `json` module to serialize Python objects to JSON strings (`dumps`/`dump`) and deserialize JSON back into Python objects (`loads`/`load`).

## 2. Simple Explanation

JSON is the **universal data language** of the web. Python converts dicts/lists to JSON text to send over networks, and parses JSON text back into Python objects.

## 3. Why It Is Used

- To exchange data with web APIs.
- To store structured config and data.
- It's the standard format for REST APIs.

## 4. Key Points

- `dumps`/`loads` work with strings; `dump`/`load` with files.
- Python `dict` ↔ JSON object; `list` ↔ array; `None` ↔ `null`.
- `indent=` pretty-prints; `sort_keys=` orders keys.
- Custom objects need a `default=` function or encoder.
- JSON keys are always strings.

## 5. Syntax

```python
import json
json.dumps(obj)              # object -> string
json.loads(text)             # string -> object
json.dump(obj, file)         # object -> file
json.load(file)              # file -> object
```

## 6. Example

```python
import json

data = {"name": "Sam", "age": 30, "skills": ["Python", "SQL"]}

text = json.dumps(data, indent=2)
print(text)

parsed = json.loads(text)
print(parsed["skills"][0])     # Python

with open("data.json", "w") as f:
    json.dump(data, f, indent=2)

with open("data.json") as f:
    loaded = json.load(f)
```

## 7. Real World Use Case

- Parsing API responses (`response.json()`).
- Storing app configuration.
- Caching structured data to disk.

## 8. Interview Questions

1. **Q:** `dumps` vs `dump`? **A:** `dumps` returns a string; `dump` writes to a file object.
2. **Q:** How are Python types mapped to JSON? **A:** dict→object, list→array, None→null, True→true.
3. **Q:** How to serialize a custom object? **A:** Provide `default=` or subclass `json.JSONEncoder`.
4. **Q:** What happens to non-string dict keys? **A:** They are coerced to strings in JSON.
5. **Q:** How to handle datetimes? **A:** Convert to ISO strings manually; JSON has no date type.

## 9. Common Mistakes

- Trying to serialize non-serializable objects (datetime, set) without a handler.
- Confusing `loads` (string) with `load` (file).
- Assuming key order/types are preserved exactly.
- Not handling malformed JSON (`JSONDecodeError`).

## 10. Advanced Notes

- `object_hook` customizes decoding into custom classes.
- For performance, `orjson`/`ujson` are faster third-party libraries.
- `ensure_ascii=False` preserves Unicode characters.
- Pydantic offers validation on top of JSON parsing.

---

**Topic 03 of 15** in [Python Intermediate](./README.md) · Follow topics in order.

[← 02 — requirements.txt](./02-requirements-txt.md) · [📚 All topics](./README.md) · [04 — CSV Handling →](./04-csv-handling.md)

[⬅️ Back to Python Intermediate](./README.md)
