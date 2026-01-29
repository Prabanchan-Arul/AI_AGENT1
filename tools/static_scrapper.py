import requests
from bs4 import BeautifulSoup
from langchain.tools import tool

@tool
def scrape_static(url: str) -> str:
    """Scrape text from static HTML pages."""
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers, timeout=10)

    soup = BeautifulSoup(response.text, "lxml")

    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()

    text = soup.get_text(separator=" ", strip=True)
    return text[:8000]
