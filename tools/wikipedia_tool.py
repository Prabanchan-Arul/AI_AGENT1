import wikipedia
from langchain.tools import tool

@tool
def search_wikipedia(query: str) -> str:
    """Search Wikipedia for a summary of a topic. Useful for general knowledge and overviews."""
    try:
        # Get up to 3 sentences summary
        return wikipedia.summary(query, sentences=3)
    except wikipedia.exceptions.DisambiguationError as e:
        return f"Disambiguation error: {e.options[:5]}"
    except wikipedia.exceptions.PageError:
        return "Page not found on Wikipedia."
    except Exception as e:
        return f"Error searching Wikipedia: {e}"
