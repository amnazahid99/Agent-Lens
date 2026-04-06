# AgentLens

AgentLens recommends the best LLMs for your agentic workflows by combining web search with local LLM analysis.

## What It Does

- Takes a description of your agentic workflow as input
- Searches the web for the latest LLM recommendations
- Uses a local LLM (Ollama) to analyze and rank the best options
- Displays recommended LLMs with key details (provider, parameters, features, cost, suitability score)
- Lists locally available Ollama models

## Requirements

- Python 3.11+
- [Ollama](https://ollama.com) running locally (for LLM analysis and listing local models)
- An OpenAI-compatible LLM endpoint (default: Ollama)

## Installation

```bash
pip install -e .
```

## Configuration

Create a `.env` file with the following variables:

```env
# Ollama endpoint (default: http://localhost:11434)
OLLAMA_BASE_URL=http://localhost:11434/v1

# Model to use for analysis (must be available in Ollama)
MODEL_NAME=llama3
```

## Usage

```bash
python agent.py
```

Then enter your agentic workflow description when prompted. For example:

```
Describe your agentic workflow: code generation with tool calling
```

The tool will display:
1. Cloud LLM recommendations ranked by suitability score
2. Locally available Ollama models

## Sample Output

```
===== AgentLens — Cloud LLM Recommendations =====

llm_name      provider    parameters    key_features                    tool_calling    cost_tier    suitability_score    description
------------  ----------  ------------  ------------------------------  --------------  -----------  -------------------  ----------------------------------------
GPT-4o        OpenAI      175B          vision, function calling, long  Yes             High         10                   Excellent for complex agentic tasks
Claude 3.5    Anthropic   175B          vision, tool use, extended ctx   Yes             High         9                    Strong reasoning and tool calling
...

===== Local Ollama Models Available =====

name             size_gb    family    parameters
---------------  --------  --------  ------------
llama3            4.9G      llama     8B
mistral          4.1G      mistral   7B
...
```

## Dependencies

- `ddgs` - DuckDuckGo search
- `openai` - OpenAI-compatible API client
- `pandas` - Data handling
- `python-dotenv` - Environment variable loading
- `requests` - HTTP requests
- `tabulate` - Table formatting