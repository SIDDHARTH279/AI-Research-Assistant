# AI Research Assistant

An LLM-powered research assistant that automates web research, evaluates retrieved sources, and generates structured research reports using LangGraph, Groq, and Tavily.

## Features

- **Web Research:** Retrieves information from the web using Tavily API.
- **LLM-Powered Analysis:** Uses Groq-hosted LLMs to analyze retrieved information.
- **Query Validation:** Identifies invalid or meaningless research queries.
- **Source Relevance Checking:** Evaluates whether retrieved sources are relevant to the research topic.
- **Conditional Workflows:** Uses LangGraph conditional routing to handle invalid queries and irrelevant sources.
- **Report Generation:** Generates structured research reports with source links.
- **Interactive UI:** Streamlit interface with research history and report visualization.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangGraph | Stateful workflow orchestration |
| LangChain | LLM integration |
| Groq | LLM inference |
| Tavily API | Web search |
| Streamlit | User interface |
| uv | Python dependency and environment management |

## Project Architecture

```text
AI Research Assistant/
│
├── app/
│   ├── graph/
│   │   ├── state.py
│   │   ├── nodes.py
│   │   └── workflow.py
│   │
│   ├── llm/
│   │   ├── model.py
│   │   ├── query_validator.py
│   │   ├── relevance_checker.py
│   │   └── report_generator.py
│   │
│   └── tools/
│       └── web_search.py
│
├── frontend/
│   └── streamlit_app.py
│
├── .env
├── .gitignore
└── pyproject.toml
```

## Workflow

1. User submits a research query.
2. Query validation checks whether the input is meaningful.
3. Tavily retrieves relevant web search results.
4. A relevance checker evaluates the retrieved sources.
5. LangGraph conditionally routes the workflow based on validation results.
6. Groq LLM analyzes relevant information.
7. A structured research report is generated with source links.

## Installation and Setup

### 1. Clone the repository

```bash
git clone <https://github.com/SIDDHARTH279/AI-Research-Assistant>
cd "01 Ai Research Assistant"
```

### 2. Install dependencies

Install [uv](https://docs.astral.sh/uv/) if you haven't already.

```bash
uv sync
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=your_groq_model_name
TAVILY_API_KEY=your_tavily_api_key
```

Get your API keys:

- [Groq Console](https://console.groq.com/)
- [Tavily](https://tavily.com/)

### 4. Run the application

```bash
uv run streamlit run frontend/streamlit_app.py
```

The Streamlit application will open in your browser.

## Testing

Run individual component tests:

```bash
uv run python test_search.py
uv run python test_llm.py
uv run python test_validator.py
uv run python test_relevance.py
uv run python test_workflow.py
uv run python test_irrelevant_workflow.py
```

## Current Implementation

The project currently supports query validation, web search, source relevance evaluation, conditional workflow execution, LLM-based research analysis, and structured report generation.

## Future Improvements

- Automated search retries and query reformulation.
- Source ranking and deduplication.
- Improved citation accuracy and research evaluation.
- SQLite-based research history persistence.
- PDF and Markdown report exports.
- Multi-step and parallel research workflows.

## License

This project is intended for educational and portfolio purposes.