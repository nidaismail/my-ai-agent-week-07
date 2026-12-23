import sys
from pathlib import Path

from dotenv import load_dotenv

# The evals test the agent's own prompt, model, and tool definitions in server/.
sys.path.insert(0, str(Path(__file__).parent.parent / "server"))
load_dotenv(Path(__file__).parent.parent.parent / ".env")
