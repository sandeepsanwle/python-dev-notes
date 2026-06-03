# 16 — File Handling

> Reading from and writing to files.

> **Learning path:** Topic **16 of 21** · **Previous:** [15 — Packages](./15-packages.md) · **Next:** [17 — Exception Handling](./17-exception-handling.md)

## Difficulty Level

- **Beginner**

## 1. Basic Definition

**File handling** is the process of opening, reading, writing, and closing files on disk using Python's built-in `open()` function and file objects.

## 2. Simple Explanation

It's how your program **saves and loads data** to/from files — like opening a notebook to read notes or write new ones, then closing it when done.

## 3. Why It Is Used

- To persist data beyond program execution.
- To read configuration, logs, CSV, and text data.
- To export reports and results.

## 4. Key Points

- Always use `with open(...)` — it auto-closes the file.
- Modes: `r` read, `w` write (truncate), `a` append, `x` create, `b` binary, `+` read/write.
- Read methods: `read()`, `readline()`, `readlines()`, or iterate line-by-line.
- Specify `encoding="utf-8"` for text.
- Iterating a file is memory-efficient for large files.

## 5. Syntax

```python
with open("file.txt", "r", encoding="utf-8") as f:
    content = f.read()

with open("out.txt", "w", encoding="utf-8") as f:
    f.write("Hello\n")
```

## 6. Example

```python
# Write
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("Line 1\n")
    f.writelines(["Line 2\n", "Line 3\n"])

# Read line by line (memory-friendly)
with open("notes.txt", encoding="utf-8") as f:
    for line in f:
        print(line.strip())

# Append
with open("notes.txt", "a", encoding="utf-8") as f:
    f.write("Line 4\n")
```

## 7. Real World Use Case

- Reading a config file at startup.
- Writing application logs.
- Importing/exporting CSV data.
- Processing large datasets line by line.

## 8. Interview Questions

1. **Q:** Why use `with open(...)`? **A:** It guarantees the file is closed even if an exception occurs (context manager).
2. **Q:** Difference between `w` and `a`? **A:** `w` truncates/overwrites; `a` appends to the end.
3. **Q:** How to read a huge file efficiently? **A:** Iterate line by line instead of `read()`-ing it all.
4. **Q:** What does `b` mode do? **A:** Opens in binary mode (bytes), e.g., for images.
5. **Q:** What happens if the file doesn't exist in `r` mode? **A:** Raises `FileNotFoundError`.

## 9. Common Mistakes

- Forgetting to close files (use `with`).
- Using `w` and accidentally erasing data.
- Ignoring encoding, causing `UnicodeDecodeError`.
- Reading a giant file fully into memory.

## 10. Advanced Notes

- `pathlib.Path` offers an object-oriented file API (`Path("x.txt").read_text()`).
- Use `os`/`shutil` for file system operations (move, copy, delete).
- `tempfile` for temporary files; `io.StringIO` for in-memory files.
- Buffering and `flush()` control when data hits disk.

---

**Topic 16 of 21** in [Python Basics](./README.md) · Follow topics in order.

[← 15 — Packages](./15-packages.md) · [📚 All topics](./README.md) · [17 — Exception Handling →](./17-exception-handling.md)

[⬅️ Back to Python Basics](./README.md)
