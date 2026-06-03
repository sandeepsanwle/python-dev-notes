#!/usr/bin/env python3
"""Apply learning-order numbering to core Python topic folders."""

from __future__ import annotations

import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]

# (folder, readme_back_label, topics: list of (num, title, old_filename_stem))
SECTIONS: list[tuple[str, str, list[tuple[str, str, str]]]] = [
    (
        "01-python-basics",
        "Python Basics",
        [
            ("01", "Variables", "variables"),
            ("02", "Data Types", "data-types"),
            ("03", "Strings", "strings"),
            ("04", "Lists", "lists"),
            ("05", "Tuples", "tuples"),
            ("06", "Sets", "sets"),
            ("07", "Dictionaries", "dictionaries"),
            ("08", "Operators", "operators"),
            ("09", "Conditions", "conditions"),
            ("10", "Loops", "loops"),
            ("11", "Functions", "functions"),
            ("12", "Arguments", "arguments"),
            ("13", "Scope", "scope"),
            ("14", "Modules", "modules"),
            ("15", "Packages", "packages"),
            ("16", "File Handling", "file-handling"),
            ("17", "Exception Handling", "exception-handling"),
            ("18", "List Comprehension", "list-comprehension"),
            ("19", "Lambda Functions", "lambda-functions"),
            ("20", "Iterators", "iterators"),
            ("21", "Generators", "generators"),
        ],
    ),
    (
        "02-python-oops",
        "Python OOP",
        [
            ("01", "Class", "class"),
            ("02", "Object", "object"),
            ("03", "Constructor", "constructor"),
            ("04", "Inheritance", "inheritance"),
            ("05", "Polymorphism", "polymorphism"),
            ("06", "Abstraction", "abstraction"),
            ("07", "Encapsulation", "encapsulation"),
            ("08", "Method Overriding", "method-overriding"),
            ("09", "Method Overloading", "method-overloading"),
            ("10", "Static Methods", "static-methods"),
            ("11", "Class Methods", "class-methods"),
            ("12", "SOLID Principles", "solid-principles"),
        ],
    ),
    (
        "03-python-intermediate",
        "Python Intermediate",
        [
            ("01", "Virtual Environment", "virtual-environment"),
            ("02", "requirements.txt", "requirements-txt"),
            ("03", "JSON Handling", "json-handling"),
            ("04", "CSV Handling", "csv-handling"),
            ("05", "Closures", "closures"),
            ("06", "Decorators", "decorators"),
            ("07", "Context Managers", "context-managers"),
            ("08", "Regex", "regex"),
            ("09", "Logging", "logging"),
            ("10", "API Calls", "api-calls"),
            ("11", "Serialization", "serialization"),
            ("12", "Multithreading", "multithreading"),
            ("13", "Multiprocessing", "multiprocessing"),
            ("14", "Asyncio", "asyncio"),
            ("15", "Memory Management", "memory-management"),
        ],
    ),
    (
        "04-python-advanced",
        "Python Advanced",
        [
            ("01", "Type Hinting", "type-hinting"),
            ("02", "Dataclasses", "dataclasses"),
            ("03", "Pydantic", "pydantic"),
            ("04", "GIL", "gil"),
            ("05", "Concurrency", "concurrency"),
            ("06", "Parallelism", "parallelism"),
            ("07", "Async Programming", "async-programming"),
            ("08", "Monkey Patching", "monkey-patching"),
            ("09", "Dependency Injection", "dependency-injection"),
            ("10", "Descriptors", "descriptors"),
            ("11", "Metaclasses", "metaclasses"),
            ("12", "Profiling", "profiling"),
            ("13", "Performance Optimization", "performance-optimization"),
        ],
    ),
]


def new_stem(num: str, slug: str) -> str:
    return f"{num}-{slug}"


def build_footer(
    folder: str,
    back_label: str,
    topics: list[tuple[str, str, str]],
    index: int,
) -> str:
    total = len(topics)
    num, title, slug = topics[index]
    file = f"{new_stem(num, slug)}.md"
    prev_link = ""
    next_link = ""
    if index > 0:
        pnum, ptitle, pslug = topics[index - 1]
        prev_link = f"[← {pnum} — {ptitle}](./{new_stem(pnum, pslug)}.md)"
    if index < total - 1:
        nnum, ntitle, nslug = topics[index + 1]
        next_link = f"[{nnum} — {ntitle} →](./{new_stem(nnum, nslug)}.md)"

    nav_parts = [p for p in (prev_link, f"[📚 All topics](./README.md)", next_link) if p]
    nav = " · ".join(nav_parts)

    return (
        f"\n\n---\n\n"
        f"**Topic {num} of {total:02d}** in [{back_label}](./README.md) · Follow topics in order.\n\n"
        f"{nav}\n\n"
        f"[⬅️ Back to {back_label}](./README.md)\n"
    )


def prerequisites(topics: list[tuple[str, str, str]], index: int) -> str:
    if index == 0:
        return "None (start here)"
    pnum, ptitle, _ = topics[index - 1]
    return f"[{pnum} — {ptitle}](./{new_stem(pnum, topics[index - 1][2])}.md)"


def update_topic_file(
    path: Path,
    num: str,
    title: str,
    slug: str,
    folder: str,
    back_label: str,
    topics: list[tuple[str, str, str]],
    index: int,
    total: int,
) -> None:
    text = path.read_text(encoding="utf-8")
    new_h1 = f"# {num} — {title}"
    text = re.sub(r"^# .+$", new_h1, text, count=1, flags=re.MULTILINE)

    learn_line = (
        f"\n> **Learning path:** Topic **{int(num)} of {total}** · "
        f"**Previous:** {prerequisites(topics, index)} · "
    )
    if index < total - 1:
        nnum, ntitle, nslug = topics[index + 1]
        learn_line += f"**Next:** [{nnum} — {ntitle}](./{new_stem(nnum, nslug)}.md)\n"
    else:
        learn_line += "**Next:** [Python OOP](../02-python-oops/README.md) (after finishing Basics)\n" if folder == "01-python-basics" else (
            "**Next:** [Python Intermediate](../03-python-intermediate/README.md)\n"
            if folder == "02-python-oops"
            else (
                "**Next:** [Python Advanced](../04-python-advanced/README.md)\n"
                if folder == "03-python-intermediate"
                else "**Next:** [Interview Preparation](../07-interview-preparation/README.md)\n"
            )
        )

    # Insert learning path after first blockquote line (summary), if not already present
    if "**Learning path:**" not in text:
        lines = text.split("\n")
        insert_at = 2
        for i, line in enumerate(lines[1:], start=1):
            if line.startswith(">") and not lines[i + 1 : i + 2]:
                insert_at = i + 1
                break
            if i > 1 and not line.startswith(">"):
                insert_at = i
                break
        lines.insert(insert_at, learn_line.rstrip())
        text = "\n".join(lines)

    footer = build_footer(folder, back_label, topics, index)
    text = re.sub(
        r"\n---\n\n(?:\*\*Topic \d+.*\n\n)?(?:.*\n\n)?\[⬅️ Back to[^\n]+\n?",
        "\n",
        text,
        flags=re.DOTALL,
    )
    text = text.rstrip() + footer
    path.write_text(text, encoding="utf-8")


def build_readme_table(topics: list[tuple[str, str, str]]) -> str:
    rows = []
    for num, title, slug in topics:
        stem = new_stem(num, slug)
        rows.append(f"| {num} | {title} | [{stem}.md](./{stem}.md) |")
    return "\n".join(rows)


def update_section_readme(folder_path: Path, back_label: str, topics: list[tuple[str, str, str]]) -> None:
    readme = folder_path / "README.md"
    text = readme.read_text(encoding="utf-8")
    table = build_readme_table(topics)
    text = re.sub(
        r"(\| # \| Topic \| File \|\n\| --- \| --- \| --- \|\n)(?:\|[^\n]+\n)+",
        r"\1" + table + "\n",
        text,
    )
    if "🗺️ Suggested Order" not in text and folder_path.name == "02-python-oops":
        insert = """

## 🗺️ Suggested Order

```mermaid
flowchart LR
    A[Class & Object] --> B[Constructor]
    B --> C[Inheritance]
    C --> D[Polymorphism & Abstraction]
    D --> E[Encapsulation]
    E --> F[Overriding & Overloading]
    F --> G[Static & Class Methods]
    G --> H[SOLID Principles]
```

> Study topics **01 → 12** in order. Learn **Class** and **Object** before **Constructor**; master **Inheritance** before **Polymorphism**.
"""
        text = text.replace("\n---\n\n[⬅️ Back to main README", insert + "\n---\n\n[⬅️ Back to main README")
    if "🗺️ Suggested Order" not in text and folder_path.name == "03-python-intermediate":
        insert = """

## 🗺️ Suggested Order

```mermaid
flowchart LR
    A[Virtual Env & requirements.txt] --> B[JSON & CSV]
    B --> C[Closures]
    C --> D[Decorators & Context Managers]
    D --> E[Regex & Logging]
    E --> F[APIs & Serialization]
    F --> G[Multithreading / Multiprocessing]
    G --> H[Asyncio]
    H --> I[Memory Management]
```

> Study topics **01 → 15** in order. Complete **Closures** before **Decorators**; finish **Basics** and **OOP** first.
"""
        text = text.replace("\n---\n\n[⬅️ Back to main README", insert + "\n---\n\n[⬅️ Back to main README")
    if "🗺️ Suggested Order" not in text and folder_path.name == "04-python-advanced":
        insert = """

## 🗺️ Suggested Order

```mermaid
flowchart LR
    A[Type Hinting & Dataclasses] --> B[Pydantic]
    B --> C[GIL & Concurrency]
    C --> D[Parallelism & Async]
    D --> E[Descriptors & Metaclasses]
    E --> F[Profiling & Optimization]
```

> Study topics **01 → 13** in order. Finish **Intermediate** (especially asyncio) before deep concurrency topics.
"""
        text = text.replace("\n---\n\n[⬅️ Back to main README", insert + "\n---\n\n[⬅️ Back to main README")
    if folder_path.name == "01-python-basics":
        note = (
            "\n\n> **Tip:** Always follow the **#** column (01 → 21). "
            "Learn **Conditions** and **Loops** before **Functions**; "
            "**Functions** before **Arguments**; **Iterators** and **Generators** last in this section.\n"
        )
        if "**Tip:**" not in text:
            text = text.replace(
                "    H --> I[Iterators & Generators]\n```",
                "    H --> I[Iterators & Generators]\n```" + note,
            )
    readme.write_text(text, encoding="utf-8")


def main() -> None:
    for folder, back_label, topics in SECTIONS:
        folder_path = REPO / folder
        total = len(topics)
        # Rename files (two-phase to avoid collisions)
        temp_moves: list[tuple[Path, Path]] = []
        for num, title, slug in topics:
            old = folder_path / f"{slug}.md"
            if not old.exists() and (folder_path / f"{num}-{slug}.md").exists():
                continue
            if old.exists():
                temp = folder_path / f"__tmp__{num}-{slug}.md"
                old.rename(temp)
                temp_moves.append((temp, folder_path / f"{new_stem(num, slug)}.md"))
        for src, dst in temp_moves:
            src.rename(dst)

        for i, (num, title, slug) in enumerate(topics):
            path = folder_path / f"{new_stem(num, slug)}.md"
            if not path.exists():
                raise FileNotFoundError(path)
            update_topic_file(
                path, num, title, slug, folder, back_label, topics, i, total
            )

        update_section_readme(folder_path, back_label, topics)
        print(f"Updated {folder} ({total} topics)")


if __name__ == "__main__":
    main()
