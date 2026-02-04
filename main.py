import asyncio
import csv
import random
from pathlib import Path
import argparse
from playwright.async_api import async_playwright, TimeoutError

# =========================
# Constants (safe globals)
# =========================

BASE_URL = "https://www.dhgate.com/wholesale/search.do?act=search&searchkey={keyword}"
DEBUG_PREFIX = "debug_page_"
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

HEADERS = [
    "itemcode",
    "title",
    "price",
    "product_url",
    "image_url",
]

# =========================
# Argument parser
# =========================

def parse_args():
    parser = argparse.ArgumentParser(
        description="DHgate product list scraper (Playwright, human-like)"
    )
    parser.add_argument(
        "--keyword",
        required=True,
        help="Search keyword, e.g. watch"
    )
    parser.add_argument(
        "--pages",
        type=int,
        default=2,
        help="Number of result pages to scrape"
    )
    parser.add_argument(
        "--output",
        default="dhgate_results.csv",
        help="Output CSV file path"
    )
    return parser.parse_args()

# =========================
# Human-like helpers
# =========================

async def human_sleep(a=1.5, b=3.0):
    await asyncio.sleep(random.uniform(a, b))

async def gradual_scroll(page):
    """
    Gradually scroll down to trigger lazy loading
    """
    last_height = 0
    for _ in range(15):
        height = await page.evaluate("document.body.scrollHeight")
        if height == last_height:
            break
        last_height = height
        await page.mouse.wheel(0, 1200)
        await human_sleep(0.6, 1.0)

# =========================
# Page extraction
# =========================

async def extract_page(page, page_num: int):
    print(f"[INFO] extracting page {page_num}")

    try:
        # Wait for main result container
        await page.wait_for_selector("ul.clearfix", timeout=20000)
    except TimeoutError:
        await page.screenshot(path=f"{DEBUG_PREFIX}{page_num}.png")
        print(f"[ALERT] page {page_num}: result container not found")
        return []

    # Trigger lazy loading
    await gradual_scroll(page)

    items = await page.query_selector_all("li[itemcode]")
    print(f"[OK] page {page_num}: {len(items)} items found")

    results = []

    for li in items:
        try:
            itemcode = await li.get_attribute("itemcode") or ""

            title_el = await li.query_selector("div.gallery-pro-name a")
            title = (await title_el.inner_text()).strip() if title_el else ""

            price_el = await li.query_selector("p.current-price strong")
            price = (await price_el.inner_text()).strip() if price_el else ""

            link_el = await li.query_selector("div.gallery-pro-name a")
            product_url = await link_el.get_attribute("href") if link_el else ""

            img_el = await li.query_selector("div.gallery-pro-img img")
            image_url = await img_el.get_attribute("src") if img_el else ""

            results.append({
                "itemcode": itemcode,
                "title": title,
                "price": price,
                "product_url": product_url,
                "image_url": image_url,
            })

        except Exception as e:
            # Do not crash entire page for one bad item
            print(f"[WARN] item parse failed: {e}")
            continue

    if not results:
        await page.screenshot(path=f"{DEBUG_PREFIX}{page_num}.png")
        print(f"[ALERT] page {page_num}: no items parsed")

    return results

# =========================
# Main entry
# =========================

async def main():
    args = parse_args()

    SEARCH_KEYWORD = args.keyword
    MAX_PAGES = args.pages
    OUTPUT_FILE = args.output

    all_results = []

    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=False,
            executable_path=CHROME_PATH,
            args=[
                "--disable-blink-features=AutomationControlled",
                "--start-maximized"
            ]
        )

        context = await browser.new_context(
            viewport=None,
            locale="en-US",
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36"
            )
        )

        page = await context.new_page()

        for page_num in range(1, MAX_PAGES + 1):
            if page_num == 1:
                url = BASE_URL.format(keyword=SEARCH_KEYWORD)
            else:
                url = BASE_URL.format(keyword=SEARCH_KEYWORD) + f"&pageNum={page_num}"

            print(f"[INFO] open page {page_num}: {url}")
            await page.goto(url, wait_until="domcontentloaded", timeout=60000)

            page_results = await extract_page(page, page_num)
            all_results.extend(page_results)

            await human_sleep(2.0, 4.0)

        await browser.close()

    # Save results
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=HEADERS)
        writer.writeheader()
        writer.writerows(all_results)

    print(f"[DONE] total items: {len(all_results)}")
    print(f"[OK] saved to {Path(OUTPUT_FILE).absolute()}")

# =========================
# Bootstrap
# =========================

if __name__ == "__main__":
    asyncio.run(main())
