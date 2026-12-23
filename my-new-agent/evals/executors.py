from google import genai

from agent.prompt import SYSTEM_PROMPT
from agent.run import MODEL
from agent.tools import TOOLS

client = genai.Client(
    http_options={"timeout": 30_000, "retry_options": {"attempts": 2}}
)


# One message in, one answer out: shows the model the real tool definitions
# without executing any of them, and records which tools it asked for.
def single_turn_with_mocks(data: dict) -> dict:
    tools = [TOOLS[name].definition() for name in data["tools"]]

    config = data.get("config", {})
    response = client.interactions.create(
        model=config.get("model", MODEL),
        system_instruction=SYSTEM_PROMPT,
        input=data["prompt"],
        tools=tools,
        generation_config={"temperature": config.get("temperature", 1.0)},
        store=False,
    )

    calls = [step for step in response.steps if step.type == "function_call"]
    return {
        "tool_calls": [{"name": call.name, "arguments": call.arguments} for call in calls],
        "tool_names": [call.name for call in calls],
        "selected_any": bool(calls),
    }
