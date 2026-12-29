# AI Agent from Scratch

Framework-free Python AI agents built with `google-genai` (`gemini-3.5-flash-lite`), FastAPI, and a React + Vite chat UI—progressing from a basic prompt to tool calling, evals, Laminar tracing, multi-round streaming, memory, sandboxed file tools, web search/context budgets, and human approval.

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
| `07-web-search-and-context/` | Lecture 7: `web_search` and `read_page` (Firecrawl) plus token-budget context clearing & summarization. |
| `08-human-approval/` | Lecture 8: `delete_file` and Allow/Deny confirmation in the chat UI before risky tools run. |
| `my-agent/` | System prompt guardrail & constraint experiments. |
| `my-new-agent/` | Full custom streaming agent with 12 tools, memory, context budget, Allow/Deny approval, evals, and unit tests. |

## Quick Start

Requires [uv](https://docs.astral.sh/uv/) and [Node.js](https://nodejs.org) 22.12+.

1. Create a root `.env` from `.env.example` with `GEMINI_API_KEY` (optional: `LMNR_PROJECT_API_KEY` for [Laminar](https://laminar.sh), `FIRECRAWL_API_KEY` from [Firecrawl](https://www.firecrawl.dev) for web tools).
2. Install and run any folder (one at a time—ports `5173` and `8100`):

```bash
cd my-new-agent   # or any lecture folder
uv sync
npm install
npm run dev       # Chat UI at http://localhost:5173
npm test          # Run unit tests
npm run eval      # Run evals
```

---

## `my-new-agent` Demo

Custom streaming agent with conversation memory, `20_000`-token context management (`context.py`), Allow/Deny human approval (`write_file`, `delete_file`), single-turn & multi-turn LLM-judge evals, `pytest` unit tests, and **12 tools**:

| Group | Tools |
| --- | --- |
| **Custom utilities** | `calculate`, `convert_units`, `convert_currency`, `search_wikipedia`, `generate_password`, `analyze_text` |
| **Web (Firecrawl)** | `web_search`, `read_page` |
| **Workspace files** | `list_files`, `read_file`, `write_file` *(approval)*, `delete_file` *(approval)* |

**Web Search & Safe Workspace Reading**

![my-new-agent Web Search and Workspace Read](screenshots/my-new-agent-web-and-files.png)

**Human Approval — `write_file` Confirmation Card**

![my-new-agent Allow write_file Approval Card](screenshots/my-new-agent-approval-write.png)

**Human Approval Denied (`delete_file`) & Workspace Sandbox Guardrail**

![my-new-agent Deny delete_file and Sandbox Refusal](screenshots/my-new-agent-deny-and-sandbox.png)

**Multi-Round Tool Chaining (Streaming UI & Server Logs)**

![my-new-agent Chat UI](screenshots/my-new-agent-chat.png)

![my-new-agent Server Logs](screenshots/my-new-agent-terminal.png)

---

## `00-starter` Demo

Upgraded with a streaming agent loop, Laminar tracing, custom eval cases (`evals/data/file_tools.json`), and three tools: `get_date_time`, `roll_dice`, and `get_weather`.

![00-starter Dice and Time Chat](screenshots/starter-tools-chat.png)

![00-starter Server Tool Logs](screenshots/starter-tools-terminal.png)

![00-starter Weather Chat](screenshots/starter-weather-chat.png)

---

## `my-agent` — System Prompt Experiments

- **Cooking-only guardrail:** [On-topic recipe](screenshots/prompt-1-cooking-on-topic.png) · [Prompt-injection refusal](screenshots/prompt-1-cooking-refusal.png)
- **General assistant:** [Plain-text replies](screenshots/prompt-2-default-assistant.png)
- **Questions-only constraint:** [No declarative sentences](screenshots/prompt-3-questions-only.png)
