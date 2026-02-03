DHgate Product List Scraper (Playwright)
Overview

This project is a reliable Playwright-based web scraper designed to extract product listing data from DHgate search result pages.

It focuses on list-only scraping (no product detail pages), with stable handling of:

Dynamic DOM rendering

Lazy-loaded images

Pagination

Advertisement identification

Human-like scrolling behavior

The script is suitable for data collection, market research, competitor analysis, and other e-commerce automation tasks.

Features

Scrapes search result pages on DHgate

Supports pagination (configurable page count)

Handles lazy-loading content via controlled scrolling

Extracts both organic and sponsored products

Outputs clean CSV data ready for Excel / BI tools

Built with Playwright (Chromium / system Chrome)

Extracted Fields
Field Name	Description
itemcode	Unique product ID
title	Product title
price	Price range (as displayed)
product_url	Product detail page URL
image_url	Main product image URL
store_name	Store / seller name
sold	Sales volume
rating	Product rating
is_ad	Whether the item is sponsored / advertised
Example Use Case

E-commerce product research

Price range comparison

Store-level market analysis

Dropshipping sourcing

Dataset generation for analytics

Tech Stack

Python 3.11

Playwright (async API)

CSV output (Excel-compatible)

The script uses human-like scrolling and timing to ensure consistent rendering of dynamic content.

How It Works (High Level)

Open DHgate search result page

Scroll gradually to trigger lazy loading

Wait for product containers to stabilize

Extract structured data from DOM

Move to next page

Save results to CSV

No login is required.

Output

File: dhgate_results.csv

Rows: ~60+ items per page

Encoding: UTF-8 (Excel compatible)

Stability & Debugging

During development, the scraper includes:

Timeout handling

Screenshot capture on unexpected states

Optional Playwright trace support for debugging

These are development safeguards, not required for normal runs.

Limitations

This project intentionally focuses on list pages only

No CAPTCHA solving or aggressive anti-bot bypass is included

Designed for small to medium batch scraping

Advanced stealth / proxy logic can be added if required.

Customization

The scraper can be easily extended to support:

Other DHgate categories

Additional fields

Detail page crawling

Proxy rotation

Scheduled runs

Disclaimer

This project is for educational and research purposes.
Users are responsible for complying with DHgate’s terms of service and local regulations.

Author

Built by an experienced Python automation developer with a focus on Playwright-based web scraping and real-world Upwork delivery standards.