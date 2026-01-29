from duckduckgo_search import DDGS
from langchain.tools import tool

@tool
def search(query: str) -> str:
    """Search the web for information using DuckDuckGo. Useful for finding URLs to scrape."""
    with DDGS() as ddgs:
        results = [r for r in ddgs.text(query, max_results=5)]
        return str(results)
