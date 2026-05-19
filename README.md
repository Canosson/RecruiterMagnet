# Recruiter Magnet

A LangGraph **Reflexion Agent** that turns a topic or experience into a LinkedIn post engineered to attract recruiter attention. The agent searches the web, drafts a post, scores it against five dimensions, and iterates until the post meets quality thresholds — all streamed live in a Streamlit UI.

---

![Demo](recruiter-magnet_demo.gif)

---

## How it works

The agent runs a **generate → critique → revise** loop. Each cycle the critique node scores the draft and decides whether to revise or terminate. The loop exits when the post scores **≥ 7 / 10** overall or hits **3 revisions** — whichever comes first.

![Agent graph](recruiter-magnet_graph.png)

| Node | What it does |
|---|---|
| `generate_post` | Calls Tavily web search, then drafts a LinkedIn post using the search context |
| `critique_post` | Scores the draft on Hook, Relevance, Authenticity, and CTA (1–10 each) and writes specific revision notes |
| `revise_post` | Rewrites the draft addressing the lowest-scoring dimension first, preserving the author's voice |

---

## Features

- **Voice calibration** — paste 2–3 of your own posts and the agent matches your sentence rhythm, vocabulary, and tone exactly
- **Persona targeting** — specify a recruiter profile (e.g. *"ML Engineer at a Series B"*) and every scoring pass tightens against that audience
- **Post history** — every run is persisted to SQLite with scores, topic, persona, and date; the last 20 runs appear in a history panel below the output
- **Live streaming** — node-by-node progress displayed in a Streamlit status box as the agent runs
- **One-click copy** — the output card has an inline Copy button that writes the post directly to the clipboard

---

## Output example

The finished post is ready to paste directly into LinkedIn's composer:

![LinkedIn composer](screenshot_linkedin.png)

---

## Setup

This project uses [`uv`](https://github.com/astral-sh/uv). Python is pinned to **3.14** via `.python-version`.

```bash
# 1. Clone and install
git clone https://github.com/Canosson/RecruiterMagnet.git
cd RecruiterMagnet
uv sync

# 2. Add environment variables
cp .env.example .env   # then fill in your keys

# 3. Run
uv run streamlit run app.py
```

### Environment variables

```
OPENAI_API_KEY=sk-...
TAVILY_API_KEY=tvly-...
LANGSMITH_TRACING=true
LANGSMITH_ENDPOINT=https://api.smith.langchain.com
LANGSMITH_API_KEY=lsv2_...
LANGSMITH_PROJECT=LangGraph-reflexion-codealong
```

`OPENAI_API_KEY` and `TAVILY_API_KEY` are required. LangSmith keys are optional (tracing only).

---

## Tech stack

| Layer | Choice |
|---|---|
| Agent framework | [LangGraph](https://github.com/langchain-ai/langgraph) |
| LLM | OpenAI `gpt-5.2` via `langchain-openai` |
| Web search | [Tavily](https://tavily.com) via `langchain-tavily` |
| Structured output | Pydantic v2 (`llm.with_structured_output`) |
| Frontend | Streamlit |
| History | SQLite (stdlib `sqlite3`) |

---

## Project structure

```
app.py              ← Streamlit UI
main.py             ← CLI entry point (dev/debug)
graph.py            ← LangGraph wiring and conditional edge
state.py            ← AgentState TypedDict
db.py               ← SQLite helpers (init, save, load)
schemas/
└── critique.py     ← PostCritique Pydantic model
nodes/
├── generate.py
├── critique.py
└── revise.py
prompts/
├── generate.py
├── critique.py
└── revise.py
tools/
└── web_search.py   ← TavilySearch wrapper
```
