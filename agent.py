from langgraph.prebuilt import create_react_agent
from llm import get_llm
from tools.static_scrapper import scrape_static
from tools.dynamic_scrapper import scrape_dynamic
from tools.search_tool import search
from tools.pdf_reader import read_pdf
from tools.screenshot_tool import capture_screenshot
from tools.file_reader import read_local_file
from tools.wikipedia_tool import search_wikipedia
from tools.arxiv_tool import search_arxiv
from tools.youtube_tool import get_youtube_transcript

def build_agent():
    llm = get_llm()
    tools = [
        scrape_static, 
        scrape_dynamic, 
        search,
        read_pdf,
        capture_screenshot,
        read_local_file,
        search_wikipedia,
        search_arxiv,
        get_youtube_transcript
    ]
    agent = create_react_agent(llm, tools)
    return agent
