# ⚙️ Automation & Scripting

> Let Python do the boring, repetitive work for you.

## 🎯 Overview

Automation uses Python scripts to handle repetitive tasks — file management, browser actions, emails, spreadsheets, and scheduled jobs — saving hours of manual effort.

## 🗺️ Roadmap

```mermaid
flowchart TD
    A[Python Basics] --> B[File Automation]
    B --> C[Excel & Email]
    C --> D[Web/Browser Automation]
    D --> E[Selenium / Playwright]
    E --> F[Task Scheduling]
    F --> G[Build Reusable Tools]
```

## 🪜 Beginner → Advanced Guide

| Level | Focus |
| --- | --- |
| Beginner | File/folder automation, CSV/Excel, simple scripts |
| Intermediate | Email, web scraping, browser automation |
| Advanced | Scheduling, packaging tools, robust error handling |

## 🧠 Required Skills

- Python core, file I/O, OS interaction
- `os`, `pathlib`, `shutil`, `subprocess`
- Selenium/Playwright basics
- Scheduling (cron / Task Scheduler)

## 📚 Topic Notes

### File Automation
Use `os`, `pathlib`, `shutil` to rename, move, copy, and organize files in bulk; `glob` to match patterns.

```python
from pathlib import Path
for f in Path("downloads").glob("*.pdf"):
    f.rename(Path("pdfs") / f.name)
```

### Browser Automation
Control a real browser to fill forms, click, scrape dynamic content, and test web apps.

### Selenium
Mature browser automation: locate elements, interact, wait for conditions. Works across browsers via WebDriver.

### Playwright
Modern, fast automation with auto-waiting, multiple browser engines, and reliable selectors. Great for testing and scraping SPAs.

### Task Scheduling
Run scripts automatically: `cron` (Linux/macOS), Task Scheduler (Windows), or `schedule`/APScheduler in Python.

### Email Automation
Send emails via `smtplib`/`email`; read with `imaplib`. Automate reports and notifications. Use app passwords/OAuth.

### Excel Automation
Read/write spreadsheets with `openpyxl`/`pandas`; generate formatted reports, charts, and pivot summaries.

## 🛠️ Recommended Projects

- Auto-organize a downloads folder by file type
- Daily report emailer
- Web form auto-filler (Selenium/Playwright)
- Excel report generator from CSV data

## 🎤 Interview Topics

- File/OS operations & cross-platform paths
- Selenium vs Playwright trade-offs
- Robust error handling & retries
- Scheduling strategies
- Ethics & rate limits in automation

## 📦 Best Libraries

`pathlib`, `shutil`, `subprocess`, `selenium`, `playwright`, `schedule`, `apscheduler`, `openpyxl`, `pyautogui`, `smtplib`.

## ✅ Best Practices

- Make scripts idempotent and safe (dry-run options).
- Add logging and error handling.
- Never hardcode credentials — use env vars / secrets.
- Respect site terms and rate limits.
- Package frequently-used scripts as CLI tools.

---

[⬅️ Back to main README](../README.md)
