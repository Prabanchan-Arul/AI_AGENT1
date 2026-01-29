from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from langchain.tools import tool

@tool
def scrape_dynamic(url: str) -> str:
    """Scrape JavaScript-rendered pages using Playwright."""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, timeout=60000)
        page.wait_for_timeout(5000)
        html = page.content()
        browser.close()

    soup = BeautifulSoup(html, "lxml")
    text = soup.get_text(separator=" ", strip=True)
    return text[:8000]
