# 🖼️ Assets

This folder holds shared images, diagrams, and other media used across the repository.

## 📁 Suggested Organization

```text
assets/
├── diagrams/      # architecture & flow diagrams (.png, .svg)
├── images/        # screenshots & illustrations
└── icons/         # badges & icons
```

## 🧭 Diagrams

Most diagrams in this repo are written inline using [Mermaid](https://mermaid.js.org/), which GitHub renders automatically in Markdown. Prefer Mermaid for version-controllable, editable diagrams:

```mermaid
flowchart LR
    A[Idea] --> B[Diagram as code] --> C[Rendered on GitHub]
```

For images that can't be expressed as code (photos, complex figures), add them here and reference with relative paths:

```markdown
![Architecture](../assets/diagrams/architecture.png)
```

## ✅ Guidelines

- Use descriptive, `kebab-case` filenames.
- Prefer SVG for diagrams (scalable, small).
- Optimize PNGs before committing.
- Keep large binaries out of the repo where possible.

---

[⬅️ Back to main README](../README.md)
