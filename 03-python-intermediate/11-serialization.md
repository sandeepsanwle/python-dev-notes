# 11 — Serialization

> Converting objects to storable/transmittable formats.

> **Learning path:** Topic **11 of 15** · **Previous:** [10 — API Calls](./10-api-calls.md) · **Next:** [12 — Multithreading](./12-multithreading.md)

## Difficulty Level

- **Intermediate**

## 1. Basic Definition

**Serialization** is the process of converting an in-memory object into a byte stream or text format (JSON, pickle, etc.) for storage or transmission; **deserialization** reverses it.

## 2. Simple Explanation

Serialization is **flattening an object into a saveable format** (like freezing food) so you can store it or send it, then reconstruct it later (thawing it back).

## 3. Why It Is Used

- To persist objects to disk or a database.
- To send objects over a network.
- To cache computed results.

## 4. Key Points

- `json`: human-readable, cross-language, limited types.
- `pickle`: Python-specific, supports most objects, **not safe** for untrusted data.
- `marshal`, `shelve`, `dill` for special cases.
- Pickle can execute arbitrary code on load — never unpickle untrusted input.
- Choose JSON for interoperability, pickle for Python-only internal use.

## 5. Syntax

```python
import json, pickle
json.dumps(obj)                 # -> str
pickle.dumps(obj)               # -> bytes
pickle.loads(data)              # bytes -> object
```

## 6. Example

```python
import pickle, json

data = {"user": "sam", "scores": [90, 85]}

# JSON (text, portable)
text = json.dumps(data)
print(json.loads(text))

# Pickle (binary, Python-only)
blob = pickle.dumps(data)
restored = pickle.loads(blob)
print(restored)

with open("state.pkl", "wb") as f:
    pickle.dump(data, f)
```

## 7. Real World Use Case

- Caching ML models or computed objects with pickle.
- Sending JSON payloads between services.
- Storing session data.

## 8. Interview Questions

1. **Q:** JSON vs pickle? **A:** JSON is portable/human-readable with limited types; pickle is Python-only, supports complex objects, but is unsafe for untrusted data.
2. **Q:** Why is pickle a security risk? **A:** Unpickling can execute arbitrary code.
3. **Q:** Can you pickle a lambda? **A:** No (use `dill` for that).
4. **Q:** What types can JSON serialize? **A:** dict, list, str, int, float, bool, None.
5. **Q:** How to version serialized data? **A:** Include a schema/version field and migrate on load.

## 9. Common Mistakes

- Unpickling data from untrusted sources.
- Assuming pickle is cross-version/cross-language compatible.
- Trying to JSON-serialize sets, datetimes, custom objects without handlers.
- Storing secrets in serialized blobs.

## 10. Advanced Notes

- Pickle protocols (`protocol=5`) improve performance and support out-of-band buffers.
- `__reduce__`/`__getstate__`/`__setstate__` customize pickling.
- For schemas/validation, use `pydantic`, `marshmallow`, or `protobuf`.
- Columnar/binary formats (Parquet, MessagePack, Avro) for big data.

---

**Topic 11 of 15** in [Python Intermediate](./README.md) · Follow topics in order.

[← 10 — API Calls](./10-api-calls.md) · [📚 All topics](./README.md) · [12 — Multithreading →](./12-multithreading.md)

[⬅️ Back to Python Intermediate](./README.md)
