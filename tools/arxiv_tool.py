import arxiv
from langchain.tools import tool

@tool
def search_arxiv(query: str) -> str:
    """Search Arxiv for scientific papers. Returns titles and abstracts of relevant papers."""
    try:
        client = arxiv.Client()
        search = arxiv.Search(
            query=query,
            max_results=3,
            sort_by=arxiv.SortCriterion.Relevance
        )
        
        results = []
        for result in client.results(search):
            results.append(f"Title: {result.title}\nURL: {result.pdf_url}\nAbstract: {result.summary[:500]}...")
            
        return "\n\n".join(results) if results else "No papers found on Arxiv."
    except Exception as e:
        return f"Error searching Arxiv: {e}"
