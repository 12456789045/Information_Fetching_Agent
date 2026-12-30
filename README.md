# Information Fetching Agent

An AI-powered document and web information retrieval application built
with **LangChain, LangGraph, FAISS, Hugging Face embeddings, and
Streamlit**. It ingests content from configured sources, retrieves
relevant passages, and uses a configurable language model to generate
context-aware answers.

## Features

- **Web content ingestion** -- Load information from configured URLs.
- **Document processing** -- Split source content into manageable,
  overlapping chunks.
- **Semantic retrieval** -- Create embeddings and index document
  chunks with FAISS.
- **RAG pipeline** -- Retrieve relevant context before generating an
  answer.
- **LangGraph workflow** -- Organize retrieval and answer generation
  into a graph-based workflow.
- **Multiple LLM providers** -- Configure Groq or Google Gemini.
- **Streamlit interface** -- Interact with the application through a
  browser-based UI.
- **Centralized configuration** -- Manage model settings, API keys,
  chunk size, and default URLs in one place.

## Architecture

```text
Configured URLs / Documents
          |
          v
   Document Loading
          |
          v
    Text Splitting
          |
          v
 Hugging Face Embeddings
          |
          v
     FAISS Index
          |
          v
       Retriever
          |
          v
   LangGraph Workflow
          |
          v
    Context + Query
          |
          v
   Configured LLM
   (Groq / Gemini)
          |
          v
     Final Answer
          |
          v
     Streamlit UI
```

## Technology Stack

Area Technology

---

Programming language Python
User interface Streamlit
LLM integration LangChain
Workflow orchestration LangGraph
Vector store FAISS
Embeddings Hugging Face
LLM providers Groq, Google Gemini
Environment configuration python-dotenv
Dependency management uv

## Project Structure

```text
Information_Fetching_Agent/
├── src/
│   └── document_search_agent/
│       ├── config/
│       │   └── config.py
│       ├── document_ingestion/
│       ├── Vectorstrore/
│       ├── Node/
│       ├── state/
│       └── graph_builder/
├── streamlit_app.py
├── main.py
├── pyproject.toml
├── requirements.txt
├── uv.lock
├── .env                  # Create locally; do not commit
└── README.md
```

_The directory names above describe the project organization; check the
repository for the current implementation details._

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/12456789045/Information_Fetching_Agent.git
cd Information_Fetching_Agent
```

### 2. Create a virtual environment

Using `uv`:

```bash
uv venv
```

Activate it in **Git Bash**:

```bash
source .venv/Scripts/activate
```

For **Windows PowerShell**:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

If the project dependencies are defined in `pyproject.toml`:

```bash
uv sync
```

Alternatively:

```bash
pip install -r requirements.txt
```

### 4. Configure API keys

Create a `.env` file in the repository root:

```env
GROQ_API_KEY=your_groq_api_key
GOOGLE_API_KEY=your_google_api_key
```

Add the key for the provider you intend to use. Keep `.env` private and
ensure it is excluded from Git.

### 5. Run the application

```bash
streamlit run streamlit_app.py
```

Open the local URL shown in your terminal.

## Configuration

The central configuration is maintained in:

```text
src/document_search_agent/config/config.py
```

It contains settings for:

- Groq and Google Gemini model providers.
- API key loading from environment variables.
- Document chunk size and overlap.
- Default source URLs.

Example model selection:

```python
from src.document_search_agent.config.config import Config

# Use Groq
llm = Config.get_llm(provider="groq")

# Or use Google Gemini
llm = Config.get_llm(provider="google")
```

Default text-splitting settings:

```python
CHUNK_SIZE = 500
CHUNK_OVERLAP = 90
```

## How It Works

1.  The application loads content from its configured source URLs.
2.  The document ingestion component processes the loaded content.
3.  Text is divided into chunks for retrieval.
4.  Hugging Face embeddings represent the chunks as vectors.
5.  FAISS indexes the vectors and supports similarity-based retrieval.
6.  The LangGraph workflow retrieves relevant context for a user query.
7.  The configured LLM generates an answer using the retrieved context.
8.  Streamlit presents the result to the user.

## Example Questions

The questions below are examples. Answers depend on the documents
currently loaded into the application.

- What are the main components of an AI agent?
- How can an AI agent use tools?
- Explain the role of planning in agentic systems.
- Summarize the key ideas in the indexed documents.

## Troubleshooting

**API key not found**

- Confirm that the `.env` file is in the project root.
- Check that the variable names match those used in the configuration.
- Restart the application after updating environment variables.

**Import or dependency errors**

- Activate the correct virtual environment.
- Run `uv sync` or install the dependencies from `requirements.txt`.
- Launch Streamlit from the repository root.

**No useful information is retrieved**

- Check that the configured URLs are reachable.
- Verify that document loading and vector indexing completed
  successfully.
- Try a question that is directly related to the loaded content.

**First run is slow**

- The embedding model may need to download and initialize the first
  time the application runs.

## Future Enhancements

Possible directions for further development:

- Add document uploads for PDF, DOCX, and TXT files.
- Display source links and citations with generated answers.
- Add conversational memory for follow-up questions.
- Support configurable retrieval and reranking strategies.
- Evaluate retrieval quality and answer groundedness.
- Add more tools and conditional routing to the LangGraph workflow.

## Contributing

Suggestions, bug reports, and contributions are welcome. You can open an
issue to report a problem or propose an improvement. For code
contributions, fork the repository, create a feature branch, and submit
a pull request.

## Author

**Hrishikesh Kulkarni**

- GitHub: [12456789045](https://github.com/12456789045)

## License

This project is licensed under the license specified in the repository's
`LICENSE` file. See [LICENSE](LICENSE) for the complete terms and
conditions.
