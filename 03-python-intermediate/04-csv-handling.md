# 04 — CSV Handling

> Reading and writing tabular CSV data.

> **Learning path:** Topic **4 of 15** · **Previous:** [03 — JSON Handling](./03-json-handling.md) · **Next:** [05 — Closures](./05-closures.md)

## Difficulty Level

- **Intermediate**

## 1. Basic Definition

**CSV handling** uses the built-in `csv` module to read and write comma-separated values — a plain-text tabular format — via readers/writers and dict-based variants.

## 2. Simple Explanation

CSV is a **spreadsheet saved as text**, where each line is a row and commas separate columns. Python reads and writes it row by row.

## 3. Why It Is Used

- To import/export tabular data (Excel, databases, reports).
- It's a universal, lightweight data interchange format.
- For data analysis and ETL pipelines.

## 4. Key Points

- `csv.reader`/`csv.writer` work with lists; `DictReader`/`DictWriter` with dicts.
- Always open files with `newline=""` to avoid blank rows.
- Handle delimiters, quoting, and headers explicitly.
- For heavy analysis, prefer `pandas.read_csv`.
- Encoding matters (`utf-8`).

## 5. Syntax

```python
import csv
with open("data.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        ...
```

## 6. Example

```python
import csv

rows = [
    {"name": "Sam", "age": 30},
    {"name": "Ana", "age": 25},
]

with open("people.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "age"])
    writer.writeheader()
    writer.writerows(rows)

with open("people.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        print(row["name"], row["age"])
```

## 7. Real World Use Case

- Exporting database query results for business teams.
- Importing bulk data uploads.
- ETL: transform CSV → clean → load into a database.

## 8. Interview Questions

1. **Q:** Why `newline=""` when opening CSV files? **A:** To prevent extra blank lines on some platforms.
2. **Q:** `reader` vs `DictReader`? **A:** `reader` yields lists; `DictReader` yields dicts keyed by header.
3. **Q:** How to handle a different delimiter? **A:** Pass `delimiter=";"` to the reader/writer.
4. **Q:** csv module vs pandas? **A:** csv is lightweight/streaming; pandas is feature-rich for analysis.
5. **Q:** How to write headers? **A:** `writer.writeheader()` with `DictWriter`.

## 9. Common Mistakes

- Omitting `newline=""` causing blank rows.
- Forgetting to write the header.
- Not setting encoding for non-ASCII data.
- Loading huge CSVs fully when streaming would do.

## 10. Advanced Notes

- `csv.Sniffer` auto-detects dialect/delimiter.
- Quoting modes (`QUOTE_MINIMAL`, `QUOTE_ALL`) control escaping.
- For large datasets, stream rows or use `pandas`/`polars` with chunks.
- Beware of fields containing commas/newlines — proper quoting handles them.

---

**Topic 04 of 15** in [Python Intermediate](./README.md) · Follow topics in order.

[← 03 — JSON Handling](./03-json-handling.md) · [📚 All topics](./README.md) · [05 — Closures →](./05-closures.md)

[⬅️ Back to Python Intermediate](./README.md)
