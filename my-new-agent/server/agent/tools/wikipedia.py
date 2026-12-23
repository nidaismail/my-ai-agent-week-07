from urllib.parse import quote

import httpx
from pydantic import BaseModel, Field

from agent.tools.tool import Tool

HEADERS = {"User-Agent": "my-new-agent/1.0 (FDE learning project)"}


class WikipediaArgs(BaseModel):
    topic: str = Field(
        min_length=1,
        description="Topic, person, place, or concept to look up on Wikipedia",
    )


def _fetch_summary(title: str) -> dict | None:
    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{quote(title.replace(' ', '_'))}"
    response = httpx.get(url, headers=HEADERS, follow_redirects=True, timeout=10)
    if response.status_code == 404:
        return None
    response.raise_for_status()
    return response.json()


def search_wikipedia(args: WikipediaArgs) -> str:
    try:
        data = _fetch_summary(args.topic)
        if data is None:
            # Fall back to Wikipedia OpenSearch to find the closest article title.
            search = httpx.get(
                "https://en.wikipedia.org/w/api.php",
                params={"action": "opensearch", "search": args.topic, "limit": 1, "format": "json"},
                headers=HEADERS,
                timeout=10,
            )
            search.raise_for_status()
            titles = search.json()[1]
            if not titles:
                return f"No Wikipedia article found for: {args.topic}"
            data = _fetch_summary(titles[0])
            if data is None:
                return f"No Wikipedia article found for: {args.topic}"
    except httpx.HTTPError as error:
        return f"Wikipedia lookup failed: {error}"

    title = data.get("title", args.topic)
    extract = (data.get("extract") or "").strip()
    page_url = data.get("content_urls", {}).get("desktop", {}).get("page", "")
    if not extract:
        return f"Found Wikipedia entry '{title}', but it has no summary text."
    if len(extract) > 600:
        extract = extract[:597].rstrip() + "..."
    return f"{title}: {extract}" + (f" ({page_url})" if page_url else "")


wikipedia_tool = Tool(
    name="search_wikipedia",
    description="Look up a concise factual summary of a topic, person, place, or event on Wikipedia",
    args=WikipediaArgs,
    execute=search_wikipedia,
)
