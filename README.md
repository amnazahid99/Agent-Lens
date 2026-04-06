# 🔍 AgentLens
**AI-Powered LLM Discovery Assistant for Agentic AI Workflows**

> Mid-Term Project | AI (ML, DL) Engineering | NAVTTC · Corvit Systems · Digital Pakistan

AgentLens helps developers, researchers, and AI students discover and compare the best Large Language Models (LLMs) for their agentic AI workflows. Describe your workflow in plain English — AgentLens searches the web for the latest LLM data, analyzes it using a local Ollama model, and outputs a clean structured comparison table.

---

## ✨ Features

- 🔎 **Web-augmented search** — uses DuckDuckGo to fetch real-time LLM info
- 🤖 **Local LLM analysis** — powered by Ollama (no OpenAI API key needed)
- 📊 **Structured table output** — ranked by suitability score for your workflow
- 🖥️ **Local model listing** — shows all locally installed Ollama models with metadata
- ⚙️ **Fully configurable** — model and endpoint set via `.env`

---

## 🗂️ Project Structure

```
agent-lens/
├── agent.py          # Core agent — web search + LLM analysis + table output
├── .env              # Environment variables (never commit this)
├── .gitignore        # Ignores .venv, .env, __pycache__, etc.
├── requirements.txt  # All dependencies
└── README.md
```

---

## ⚙️ Requirements

- Python 3.11+
- [Ollama](https://ollama.com) installed and running locally
- `minimax-m2.5:cloud` or any chat model pulled in Ollama

---

## 🚀 Installation

### 1. Clone / create the project folder
```bash
mkdir agent-lens && cd agent-lens
```

### 2. Create virtual environment with uv
```bash
uv init
uv venv
```

### 3. Install dependencies
```bash
uv add openai ddgs pandas python-dotenv requests tabulate
```

### 4. Start Ollama (in a separate terminal)
```bash
ollama serve
```

### 5. Verify your model is available
```bash
ollama list
```

If `minimax-m2.5:cloud` is not listed, pull a model:
```bash
ollama pull llama3.1:8b
```

---

## 🔧 Configuration

Create a `.env` file in the project root:

```env
OLLAMA_BASE_URL=http://localhost:11434/v1
MODEL_NAME=minimax-m2.5:cloud
```

> ⚠️ Never commit your `.env` file. It is already listed in `.gitignore`.

---

## ▶️ Usage

```bash
uv run agent.py
```

Enter your workflow description when prompted:

```
Describe your agentic workflow: I want to build a coding agent that writes, runs, and debugs Python code automatically
```

---

## 📊 Sample Output

```
===== AgentLens — Cloud LLM Recommendations =====

+-----------------+-----------+----------+--------------------------------+--------------+-----------+-------------------+------------------------------------------+
| llm_name        | provider  | params   | key_features                   | tool_calling | cost_tier | suitability_score | description                              |
+-----------------+-----------+----------+--------------------------------+--------------+-----------+-------------------+------------------------------------------+
| GPT-4o          | OpenAI    | Unknown  | tool calling, code interpreter | Yes          | High      | 10                | Best-in-class for autonomous coding      |
|                 |           |          | long context, multimodal       |              |           |                   | agents with reliable function execution. |
+-----------------+-----------+----------+--------------------------------+--------------+-----------+-------------------+------------------------------------------+
| Claude 3.5      | Anthropic | Unknown  | tool use, extended thinking,   | Yes          | Medium    | 9                 | Excellent reasoning for debugging and    |
| Sonnet          |           |          | code generation, long context  |              |           |                   | multi-step code generation workflows.    |
+-----------------+-----------+----------+--------------------------------+--------------+-----------+-------------------+------------------------------------------+
...

===== Local Ollama Models Available =====

+-------------------------+-----------+------------+------------+
| name                    |   size_gb | family     | parameters |
+-------------------------+-----------+------------+------------+
| minimax-m2.5:cloud      |       0.0 | N/A        | N/A        |
| llama3.1:8b             |       4.9 | llama      | 8.0B       |
| qwen2.5:3b              |       1.9 | qwen2      | 3.1B       |
| qwen2.5:1.5b            |       1.0 | qwen2      | 1.5B       |
| llama3:latest           |       4.7 | llama      | 8.0B       |
| nomic-embed-text:latest |       0.3 | nomic-bert | 137M       |
+-------------------------+-----------+------------+------------+
```

---

## 💡 Example Queries

| Workflow Type | Example Query |
|---|---|
| Customer Support | `I want to build a customer support chatbot that answers FAQs` |
| Marketing | `I am building a marketing agent that creates and schedules social media posts` |
| Coding Agent | `I need an agent that writes, runs, and debugs Python code automatically` |
| Research | `I want an agent that searches the web and summarizes news articles` |
| Data Analysis | `I need an agent that reads CSV files, analyzes data, and generates reports` |

---

## 📦 Dependencies

| Package | Purpose |
|---|---|
| `openai` | OpenAI-compatible SDK for calling Ollama |
| `ddgs` | DuckDuckGo web search |
| `pandas` | Data structuring and DataFrame handling |
| `python-dotenv` | Load environment variables from `.env` |
| `requests` | Fetch local Ollama model list |
| `tabulate` | Clean bordered table output in terminal |

---

## 🔬 How It Works

```
User Query
    │
    ▼
DuckDuckGo Search ──► Fetch top 5 results for "best LLMs for [workflow] 2025"
    │
    ▼
Ollama (minimax-m2.5:cloud) ──► Analyze query + search results
    │                            Return structured JSON (llm_name, provider,
    │                            parameters, key_features, tool_calling,
    │                            cost_tier, suitability_score, description)
    ▼
Tabulate ──► Render clean grid tables in terminal
    │
    ▼
Local Ollama API ──► List installed models with metadata
```

---

## 📝 Technical Notes

The OpenAI Python SDK is pointed at the local Ollama server (`http://localhost:11434/v1`) which exposes an OpenAI-compatible `/v1/chat/completions` endpoint. This means no OpenAI API key is required — everything runs locally and privately.

---
