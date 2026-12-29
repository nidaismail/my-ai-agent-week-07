# AI Agent from Scratch

Framework-free Python AI agents built with `google-genai` (`gemini-3.5-flash-lite`), FastAPI, and a React + Vite chat UI—progressing from a basic prompt to tool calling, evals, Laminar tracing, multi-round streaming, conversation memory, sandboxed file tools, web search/context budgets, and human approval.

## Folders

| Folder | Summary |
| --- | --- |
| `00-starter/` | Hands-on build: streaming agent loop, Laminar tracing, evals, and 3 tools (`get_date_time`, `roll_dice`, `get_weather`). |
| `01-intro-to-agents/` | Lecture 1: basic FastAPI + Gemini chat. |
| `02-tool-calling/` | Lecture 2: single-round tool calling (`get_date_time`). |
| `03-single-turn-evals/` | Lecture 3: mocked tool-selection evals and Laminar tracing. |
| `04-the-agent-loop/` | Lecture 4: multi-round agent loop with NDJSON streaming. |
| `05-multi-turn-evals/` | Lecture 5: conversation memory and multi-turn evals with an LLM judge. |
| `06-file-tools/` | Lecture 6: real file tools (`list`, `read`, `write`) sandboxed inside `workspace/` with unit tests. |
| `07-web-search-and-context/` | Lecture 7: `web_search` and `read_page` (Firecrawl) plus context clearing & summarization within a token budget. |
| `08-human-approval/` | Lecture 8: `delete_file` and Allow/Deny confirmation in the chat UI before risky tools run. |
| `my-agent/` | System prompt guardrail & constraint experiments. |
| `my-new-agent/` | Custom streaming agent with 6 new tools and a 9-case eval suite. |

## Quick Start

Requires [uv](https://docs.astral.sh/uv/) and [Node.js](https://nodejs.org) 22.12+.

1. Create a root `.env` from `.env.example` with `GEMINI_API_KEY` (plus optional `LMNR_PROJECT_API_KEY` for [Laminar](https://laminar.sh), and `FIRECRAWL_API_KEY` from [Firecrawl](https://www.firecrawl.dev) for Lecture 7+).
2. Install and run any folder (one at a time—ports `5173` and `8100`):

```bash
cd my-new-agent   # or any lecture folder
uv sync
npm install
npm run dev       # Chat UI at http://localhost:5173
npm run eval      # Run evals
npm test          # Run unit tests (from lecture 6)
```

---

## `00-starter` Demo

Upgraded with a streaming agent loop, Laminar tracing, custom eval cases (`evals/data/file_tools.json`), and three tools: `get_date_time`, `roll_dice`, and `get_weather` (Open-Meteo).

**Dice & Date/Time — Single & Parallel Tool Calls**

![00-starter Dice and Time Chat](screenshots/starter-tools-chat.png)

![00-starter Server Tool Logs](screenshots/starter-tools-terminal.png)

**Live Weather Tool & Capability Guardrail**

![00-starter Weather Chat](screenshots/starter-weather-chat.png)

---

## `my-new-agent` Demo

Custom streaming agent with 6 tools and a 9-case tool-selection eval suite (`evals/data/my_tools.json`):

| Tool | Purpose |
| --- | --- |
| `calculate` | Safe AST-based math evaluator |
| `convert_units` | Length, weight, and temperature conversion |
| `convert_currency` | Live exchange rates (supports `USD`, `PKR`, `EUR`, etc.) |
| `search_wikipedia` | Concise Wikipedia summaries |
| `generate_password` | Cryptographically secure random passwords |
| `analyze_text` | Exact word, character, sentence, and reading-time counts |

**Multi-Round Tool Chaining (Streaming UI & Server Logs)**

![my-new-agent Chat UI](screenshots/my-new-agent-chat.png)

![my-new-agent Server Logs](screenshots/my-new-agent-terminal.png)

---

## `my-agent` — System Prompt Experiments

- **Cooking-only guardrail:** [On-topic recipe](screenshots/prompt-1-cooking-on-topic.png) · [Prompt-injection refusal](screenshots/prompt-1-cooking-refusal.png)
- **General assistant:** [Plain-text replies](screenshots/prompt-2-default-assistant.png)
- **Questions-only constraint:** [No declarative sentences](screenshots/prompt-3-questions-only.png)
