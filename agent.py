import os, json, re, requests
from ddgs import DDGS
from openai import OpenAI
from tabulate import tabulate
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(base_url=os.getenv("OLLAMA_BASE_URL"), api_key="ollama")

PROMPT = """You are an LLM expert. Using the web search results provided, recommend 5 LLMs for the given agentic workflow.
Return ONLY a valid JSON array. Each object must have exactly these keys:
llm_name, provider, parameters, key_features, tool_calling, cost_tier, suitability_score, description.
Rules:
- key_features: comma-separated list of 3-4 capabilities (e.g. "tool calling, long context, code generation")
- tool_calling: must be exactly "Yes" or "No"
- cost_tier: must be exactly one of "Free", "Low", "Medium", "High"
- suitability_score: integer between 1 and 10
- description: one short sentence
- No markdown, no code blocks, no explanation, no extra text outside the array."""

def web_search(query: str) -> str:
    results = DDGS().text(f"best LLMs for {query} agentic workflow 2025", max_results=5)
    return "\n".join(f"{r['title']}: {r['body']}" for r in results)

def search_llms(query: str) -> pd.DataFrame:
    print("\nSearching web for latest LLM info...")
    context = web_search(query)
    response = client.chat.completions.create(
        model=os.getenv("MODEL_NAME"),
        messages=[
            {"role": "system", "content": PROMPT},
            {"role": "user", "content": f"Workflow: {query}\n\nWeb Search Results:\n{context}"}
        ],
        temperature=0.3,
    )
    raw  = response.choices[0].message.content
    raw  = re.sub(r"```json|```", "", raw).strip()
    data = json.loads(re.search(r"\[.*\]", raw, re.DOTALL).group(0))
    return pd.DataFrame(data).sort_values("suitability_score", ascending=False)

def list_local_models() -> pd.DataFrame:
    models = requests.get("http://localhost:11434/api/tags").json().get("models", [])
    rows = [{"name": m["name"], "size_gb": round(m["size"] / 1e9, 1),
             "family": m.get("details", {}).get("family", "N/A"),
             "parameters": m.get("details", {}).get("parameter_size", "N/A")} for m in models]
    return pd.DataFrame(rows)

if __name__ == "__main__":
    query = input("Describe your agentic workflow: ")

    df = search_llms(query)
    df["key_features"] = df["key_features"].str.wrap(30)
    df["description"]  = df["description"].str.wrap(40)
    print("\n===== AgentLens — Cloud LLM Recommendations =====\n")
    print(tabulate(df, headers="keys", tablefmt="grid", showindex=False))

    print("\n===== Local Ollama Models Available =====\n")
    local_df = list_local_models()
    print(tabulate(local_df, headers="keys", tablefmt="grid", showindex=False))