# Developer Research Assistant

Multi-agent system using **official MCP servers** (GitHub + Brave Search) with LangGraph and Groq.

## Architecture

```
User question → Supervisor (LLM) → GitHub Agent + Search Agent (parallel) → Merge → Answer
```

| Agent | Official MCP Server | Tools |
|-------|---------------------|-------|
| `github` | GitHub Remote MCP (`api.githubcopilot.com`) | issues, PRs, code search, repo files |
| `search` | `@brave/brave-search-mcp-server` (via `npx`) | web search, news, summaries |

## Prerequisites

- Python 3.10+
- Node.js 18+ (`npx` required for Brave Search MCP server)
- API keys: Groq, GitHub PAT, Brave Search

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env
# Add your keys to .env
```

### API keys

| Variable | Where to get it |
|----------|-----------------|
| `GROQ_API_KEY` | https://console.groq.com |
| `GITHUB_PERSONAL_ACCESS_TOKEN` | GitHub → Settings → Developer settings → Personal access tokens |
| `BRAVE_API_KEY` | https://brave.com/search/api |

## Run

```bash
python main.py
```

## Example questions

```text
"Search the web for FastAPI timeout fixes"
"List open issues in my repo owner/repo-name"
"Find JWT best practices online and check GitHub issues about auth in owner/repo"
```

## Project structure

```
agents/
  github_agent.py   → GitHub MCP
  search_agent.py   → Brave Search MCP
  supervisor.py     → routes questions to agents
graph.py            → LangGraph orchestration
main.py             → entry point
state.py            → shared state
```
