# AI Scraping Research Agent

A powerful, interactive CLI agent built with LangChain and LangGraph that leverages multiple tools to perform deep research across the web, scientific papers, and video content.

## 🚀 Features

- **Interactive CLI**: Continuous research session with contextual memory.
- **Web Search**: Integrated DuckDuckGo search for finding relevant URLs.
- **Deep Scraping**: Support for both static (BeautifulSoup) and dynamic (Playwright) web pages.
- **Specialized Tools**:
  - **🌐 Wikipedia**: Quick topic summaries.
  - **🔬 Arxiv**: Access to scientific papers and abstracts.
  - **📊 PDF Reader**: Extract text from online or local PDF documents.
  - **📸 Screenshot Tool**: Capture webpage snapshots.
  - **📄 File Reader**: Process local text files for extra context.
  - **🎬 YouTube Transcripts**: Extract knowledge from educational videos.
- **Session Management**:
  - `save`: Export research results to `scraped_results.txt`.
  - `clear`: Reset conversation memory and screen.
  - `exit`: Securely close the session.

## 🛠 Installation

1. **Clone the repository**:

   ```bash
   git clone <repository-url>
   cd scraping_agent
   ```

2. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

3. **Install Playwright Browsers**:

   ```bash
   playwright install
   ```

4. **Ensure Ollama is running**:
   The agent uses `llama3.1:8b` via Ollama. Make sure you have it installed and running:
   ```bash
   ollama run llama3.1:8b
   ```

## 📖 Usage

You can start the agent using the provided shell script:

```bash
./run.sh
```

Alternatively, run it directly with Python:

```bash
python3 main.py
```

### Example Queries:

- "Search Wikipedia for Artificial Intelligence"
- "Find the latest papers on Arxiv about LLMs"
- "Capture a screenshot of https://www.google.com"
- "Summarize this PDF: https://example.com/file.pdf"

## 📁 Project Structure

- `main.py`: Entry point for the interactive CLI.
- `agent.py`: Agent logic and tool registration.
- `llm.py`: LLM configuration (Ollama).
- `tools/`: Individual tool implementations.
- `screenshots/`: Storage for captured webpage snapshots.
- `scraped_results.txt`: Log of saved research results.

## 📄 License

MIT
