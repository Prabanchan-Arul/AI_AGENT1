import requests
from pypdf import PdfReader
from io import BytesIO
from langchain.tools import tool

@tool
def read_pdf(path: str) -> str:
    """Read and extract text from a PDF file. The path can be a local file path or a URL."""
    try:
        if path.startswith("http"):
            response = requests.get(path, timeout=15)
            f = BytesIO(response.content)
        else:
            f = open(path, "rb")
            
        reader = PdfReader(f)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
            
        if not path.startswith("http"):
            f.close()
            
        return text[:10000] # Cap text to avoid token limits
    except Exception as e:
        return f"Error reading PDF: {e}"
