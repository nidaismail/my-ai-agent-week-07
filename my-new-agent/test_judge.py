import evals  # loads GEMINI_API_KEY from ../.env
from evals.evaluators import llm_judge

target = {"original_task": "Read config.json and report the API endpoint"}
tool_results = [
    {
        "name": "read_file",
        "result": '{"apiEndpoint": "https://api.example.com/v1", "port": 8080}',
    }
]

print("Wrong answer:")
score1 = llm_judge(
    {"text": "The API endpoint is https://api.other.com/v2", "tool_results": tool_results},
    target,
)
print("  returned:", score1)

print("\nVague answer:")
score2 = llm_judge(
    {"text": "I read the file. It has an endpoint.", "tool_results": tool_results},
    target,
)
print("  returned:", score2)