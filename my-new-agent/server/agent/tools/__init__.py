from agent.tools.calculator import calculator_tool
from agent.tools.currency import currency_tool
from agent.tools.password import password_tool
from agent.tools.text_stats import text_stats_tool
from agent.tools.tool import Tool
from agent.tools.unit_converter import unit_converter_tool
from agent.tools.wikipedia import wikipedia_tool

# All 6 tools the agent can use, by name.
TOOLS: dict[str, Tool] = {
    tool.name: tool
    for tool in [
        calculator_tool,
        unit_converter_tool,
        currency_tool,
        wikipedia_tool,
        password_tool,
        text_stats_tool,
    ]
}
