from playwright.sync_api import sync_playwright

def scrape_page(url, browser=None):
    if browser is not None:
        page = browser.new_page()
        page.goto(url, wait_until="domcontentloaded", timeout=15000)
        title = page.title()
        text = page.inner_text("body", timeout=8000)
        page.close()
        return {"url": url, "title": title, "text": text[:5000]}

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        return scrape_page(url, browser)