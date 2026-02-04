# DHgate Product Listing Scraper (Playwright)

A production-ready Playwright automation script for scraping **DHgate search result pages**,  
designed for real-world freelance delivery on platforms like **Upwork**.

This project focuses on **stability, clarity, and maintainability**, rather than aggressive or unsafe scraping techniques.

---

## Features

- Scrape DHgate **search result listings**
- Support for **pagination**
- Handles **lazy-loaded content** via gradual scrolling
- Export clean data to **CSV**
- Parameterized execution (keyword, pages, output file)
- Uses **system-installed Google Chrome** (not Playwright Chromium)
- Built with **Playwright (async API)**

---

## Extracted Fields

Each product record includes:

- `itemcode`
- `title`
- `price`
- `product_url`
- `image_url`

---

## Scope & Delivery

This scraper focuses **only on DHgate search result pages**.

### Included
- Search result listing pages
- Pagination
- Lazy-loaded content
- CSV export

### Not Included by Default
- Product detail page scraping
- Login / account-based content
- CAPTCHA solving
- Aggressive anti-bot bypass

> These features can be added on request, depending on client requirements.

---

## Requirements

- Python 3.9+
- Google Chrome (system installed)
- Windows / macOS / Linux

---

## Installation

```bash
pip install -r requirements.txt
playwright install
