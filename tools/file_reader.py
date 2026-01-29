from langchain.tools import tool

@tool
def read_local_file(path: str) -> str:
    """Read the content of a local text file. Path must be an absolute or relative path to a text file."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        return content[:10000] # Cap text
    except Exception as e:
        return f"Error reading file: {e}"
