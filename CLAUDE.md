# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What This Is
A LangGraph **Reflexion Agent** that takes a user's topic/experience and iteratively generates, critiques, and revises a LinkedIn post until it meets quality thresholds designed to attract recruiter attention. A Streamlit frontend (`app.py`) wraps the agent with voice calibration, persona targeting, and post history features.

## Setup & Running

This project uses `uv`. Python version is pinned to 3.14 via `.python-version`.

```bash
# Install dependencies
uv add langgraph langchain-openai langchain-tavily pydantic python-dotenv streamlit

# Run Streamlit UI (primary interface)
uv run streamlit run app.py

# Run CLI (debug/dev)
uv run main.py
```

Environment variables are loaded from `.env`. Required keys: `OPENAI_API_KEY`, `TAVILY_API_KEY`. LangSmith tracing is also configured (`LANGSMITH_TRACING`, `LANGSMITH_API_KEY`, `LANGSMITH_PROJECT`).

> **Critical:** `load_dotenv()` must be called before any import that transitively loads `graph.py`. `TavilySearch` is instantiated at module level inside `tools/web_search.py`, so importing `graph` before the env is loaded raises a `ValidationError` on `TAVILY_API_KEY`. Both `app.py` and `main.py` follow this pattern:
> ```python
> from dotenv import load_dotenv
> load_dotenv()          # ← must come first
> from graph import graph
> ```

## Architecture

The agent runs a **generate → critique → (revise → critique)* → END** loop via LangGraph.

**Data flow through `AgentState` (state.py):**
- `topic` → input from user
- `search_results` → Tavily output, populated by `generate` node
- `draft` → current post text, written by `generate`, overwritten by `revise`
- `critique` → `PostCritique` Pydantic object, written by `critique` node
- `iterations` → incremented by `revise` node
- `final_post` → set on termination
- `voice_samples` → optional: raw pasted posts for style calibration
- `target_persona` → optional: e.g. `"ML Engineer at a Series B startup"`

**Graph wiring (graph.py):**
```
generate_post → critique_post → {should_continue?}
                                  ├── "revise" → revise_post → critique_post
                                  └── "end" → END
```

Termination fires when `critique.overall_score >= 7` OR `iterations >= 3`.

**`PostCritique` schema (schemas/critique.py):** scores `hook_score`, `relevance_score`, `authenticity_score`, `cta_score`, `overall_score` (all 1–10), plus `feedback: str` and `should_continue: bool`. The critique node uses `llm.with_structured_output(PostCritique)`.

**LLM:** `gpt-5.2` via `langchain-openai`. Each node instantiates its own `ChatOpenAI(model="gpt-5.2", temperature=0)`. This model name is non-standard — do not change it.

**Tavily:** uses `TavilySearch` from `langchain-tavily` (not the deprecated `TavilySearchResults` from `langchain-community`). The new API returns `{"results": [...]}` — access results via `response["results"]`.

**Database:** `db.py` manages a SQLite file (`post_history.db`) using stdlib `sqlite3`. `init_db()` is called on app startup; `save_run()` persists each completed run; `load_history(limit=20)` powers the history panel.

## Project Structure

```
app.py                  # Streamlit UI (primary interface)
main.py                 # CLI entry point
graph.py                # LangGraph graph: nodes, edges, routing
state.py                # AgentState TypedDict
db.py                   # SQLite persistence (post_history.db)
schemas/
└── critique.py         # PostCritique Pydantic model
nodes/
├── generate.py         # Node: first draft (uses web search)
├── critique.py         # Node: score + feedback → PostCritique
└── revise.py           # Node: rewrite based on critique
tools/
└── web_search.py       # TavilySearch wrapper
prompts/
├── generate.py         # System prompt: generation
├── critique.py         # System prompt: critique
└── revise.py           # System prompt: revision
```

## Prompt Constraints
- **generate:** first person, 150–250 words, use Tavily context naturally (don't quote directly). Supports `{voice_block}` and `{persona_block}` injection — both collapse to `""` when unused.
- **critique:** score conservatively (7 = genuinely good), reference exact lines in feedback. Supports `{persona_block}` injection.
- **revise:** address lowest-scoring dimension first, preserve author voice, no hashtags unless original had them. Supports `{voice_block}` and `{persona_block}` injection.

## Validation
Do not use `TESTING.ipynb`. Validate via `uv run python -c "..."` or by running the app directly.
