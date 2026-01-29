import os
from playwright.sync_api import sync_playwright
from langchain.tools import tool
from datetime import datetime

@tool
def capture_screenshot(url: str) -> str:
    """Capture a screenshot of a webpage and save it. Returns the filename of the screenshot."""
    os.makedirs("screenshots", exist_ok=True)
    filename = f"screenshots/screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            page.goto(url, timeout=60000)
            page.screenshot(path=filename)
            browser.close()
        return f"Screenshot saved as {filename}"
    except Exception as e:
        return f"Error capturing screenshot: {e}"
