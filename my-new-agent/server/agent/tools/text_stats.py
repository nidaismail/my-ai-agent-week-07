import re
from collections import Counter

from pydantic import BaseModel, Field

from agent.tools.tool import Tool


class TextStatsArgs(BaseModel):
    text: str = Field(
        min_length=1,
        description="The text to count words, characters, sentences, and top keywords in",
    )


def analyze_text(args: TextStatsArgs) -> str:
    text = args.text
    words = re.findall(r"[A-Za-z0-9']+", text)
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    chars_total = len(text)
    chars_no_spaces = len(re.sub(r"\s+", "", text))
    reading_seconds = max(1, round(len(words) / 200 * 60))

    top_words = Counter(w.lower() for w in words).most_common(3)
    top_summary = ", ".join(f"{word} ({count})" for word, count in top_words) or "none"

    return (
        f"Words: {len(words)} | "
        f"Characters: {chars_total} ({chars_no_spaces} without spaces) | "
        f"Sentences: {len(sentences)} | "
        f"Est. reading time: ~{reading_seconds}s | "
        f"Top words: {top_summary}"
    )


text_stats_tool = Tool(
    name="analyze_text",
    description=(
        "Accurately count words, characters (with and without spaces), sentences, "
        "reading time, and most frequent words in a piece of text"
    ),
    args=TextStatsArgs,
    execute=analyze_text,
)
