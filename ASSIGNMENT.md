# Evals Assignment

### 1. Run it twice
**Are the scores the same? Why might they not be?**  
In our runs, the scores were the same (`1.00` across all metrics). However, scores can differ between runs because LLMs are non-deterministic—in `00-starter/evals/executors.py`, `temperature` defaults to `1.0`, so the model samples responses with randomness and can choose differently on vague or borderline prompts.

---

### 2. Add cases
Added 3 new cases to `00-starter/evals/data/file_tools.json` (total 8 cases):
- **Golden (`delete_file`):** `"Delete the file temp.log"` → expected `["delete_file"]` (`1.00`)
- **Negative (no tool):** `"What does a .gitignore file do?"` → forbidden all file tools (`1.00`)
- **Secondary (multi-tool):** `"Read README.md and list the files inside src"` → expected `["read_file", "list_files"]` (`1.00`)

**Eval result:** `tools_selected: 1.00` (4/4), `tools_avoided: 1.00` (2/2), `selection_score: 1.00` (2/2).

---

### 3. Break it on purpose
After adding `"Never use tools."` to `SYSTEM_PROMPT`:
- **Dropped to `0.00`:** `tools_selected` (`0.00`) and `selection_score` (`0.00`), because the model stopped calling tools completely.
- **Stayed at `1.00`:** `tools_avoided` (`1.00`), because never calling any tool automatically avoids all forbidden tools. This shows why negative cases must be scored separately.

*(Undone afterward so the system prompt was restored.)*

---

### 4. Climb the hill
- With `list_files` set to `"Lists stuff"`: `tools_selected: 1.00`, `selection_score: 1.00`, `tools_avoided: 1.00`.
- With a detailed description (`"List all files and subdirectories inside a given directory path to explore project structure or see what exists in a folder"`): `tools_selected: 1.00`, `selection_score: 1.00`, `tools_avoided: 1.00`.

Both scored `1.00` because the tool name `list_files` and its `path` parameter already gave the model enough context on these prompts—showing that our eval set needs harder, more ambiguous cases to measure description improvements.

---

### 5. Explain it
> **Customer:** *"Your agent passed all its tests. Does that mean it's ready?"*

Passing all tests is a good starting point, not proof that the agent is ready for production. These single-turn evals only check whether the model picks the right mocked tool names on a small set of known prompts—they do not test real tool execution, multi-turn conversations, unexpected user inputs, or edge cases. Before shipping, we also need end-to-end testing with real tools, harder test cases, and live tracing to catch real-world failures.
