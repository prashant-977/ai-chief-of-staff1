from browser.web_runner import scrape_page
from playwright.sync_api import sync_playwright

def browser_agent(state):
    urls = [
        "https://github.com/features/copilot",
        "https://www.anthropic.com/claude-code",
        "https://openai.com/codex"
    ]

    findings = []

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        try:
            for url in urls:
                try:
                    findings.append(scrape_page(url, browser))
                except Exception as error:
                    findings.append({
                        "url": url,
                        "error": str(error)
                    })
        finally:
            browser.close()

    state["browser_findings"] = {
        "sources": findings
    }

    return state
