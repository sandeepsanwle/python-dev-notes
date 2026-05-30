# 🕷️ Web Scraping

> Extract data from websites programmatically.

> ⚠️ **Scrape responsibly:** respect `robots.txt`, terms of service, rate limits, and copyright/privacy laws.

## 🎯 Overview

Web scraping collects data from websites using Python. From simple HTML parsing to large-scale crawling and handling dynamic JavaScript pages.

## 🗺️ Roadmap

```mermaid
flowchart TD
    A[Python + HTTP] --> B[Requests]
    B --> C[BeautifulSoup]
    C --> D[Scrapy]
    D --> E[Selenium - Dynamic Pages]
    E --> F[Anti-bot & Proxies]
    F --> G[Pipelines & Storage]
```

## 🪜 Beginner → Advanced Guide

| Level | Focus |
| --- | --- |
| Beginner | Requests + BeautifulSoup, parsing static HTML |
| Intermediate | Scrapy spiders, pagination, data pipelines |
| Advanced | Dynamic pages (Selenium), anti-bot handling, proxies, scale |

## 🧠 Required Skills

- Python, HTTP, HTML/CSS selectors
- Requests & parsing
- Async/concurrency for scale
- Ethics & legality

## 📚 Topic Notes

### BeautifulSoup
Parse and navigate HTML/XML; find elements by tag, class, id, or CSS selectors. Best for small/simple scraping.

```python
import requests
from bs4 import BeautifulSoup
html = requests.get(url, timeout=10).text
soup = BeautifulSoup(html, "html.parser")
titles = [h.text for h in soup.select("h2.title")]
```

### Scrapy
A full scraping framework: spiders, item pipelines, middlewares, auto-throttling, and export. Best for large, structured crawls.

### Selenium
Drives a real browser to scrape JavaScript-rendered content and interact with pages. Slower but handles dynamic sites.

### Requests
The HTTP workhorse for fetching pages, sending headers/cookies, and handling sessions. Pair with parsers.

### Anti-bot Handling
Sites detect bots via rate, headers, fingerprints, and CAPTCHAs. Mitigate with realistic headers, delays, sessions, and (where allowed) headless browsers.

### Proxy Usage
Rotate IPs/proxies to distribute requests and avoid blocks. Use ethically and legally; respect target load.

## 🛠️ Recommended Projects

- News headline aggregator
- Price tracker for products
- Job listing scraper with Scrapy
- Dynamic site scraper with Selenium/Playwright

## 🎤 Interview Topics

- Static vs dynamic page scraping
- BeautifulSoup vs Scrapy vs Selenium
- Handling pagination & rate limits
- Respecting robots.txt & legality
- Scaling & avoiding blocks

## 📦 Best Libraries

`requests`, `beautifulsoup4`, `lxml`, `scrapy`, `selenium`, `playwright`, `httpx`, `parsel`.

## ✅ Best Practices

- Check `robots.txt` and terms of service.
- Add delays and identify your bot (User-Agent).
- Cache responses; avoid hammering servers.
- Handle failures/retries gracefully.
- Store data cleanly (CSV/DB) with validation.

---

[⬅️ Back to main README](../README.md)
