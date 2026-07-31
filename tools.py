import os
from datetime import datetime

import arxiv
import requests
from duckduckgo_search import DDGS
from langchain_core.tools import tool

NOTES_FILE = os.path.join(os.path.dirname(__file__), "digest.md")

@tool
def web_search(query: str) -> str:
    """Search the web for current information. Use this for general questions,
    news, or anything that needs up-to-date results beyond your training data.
    Args:
        query: The search query string.
    """
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=5))
        if not results:
            return "No results found."
        formatted = []
        for r in results:
            formatted.append(f"- {r['title']}: {r['body']}\n  Source: {r['href']}")
        return "\n".join(formatted)
    except Exception as e:
        return f"Search failed: {e}"


@tool
def arxiv_search(query: str, max_results: int = 5) -> str:
    """Search arXiv for recent academic papers on a topic. Use this when the
    user asks about research, papers, or academic developments in AI/ML.

    Args:
        query: Topic or keywords to search for on arXiv.
        max_results: Number of papers to return (default 5).
    """
    try:
        search = arxiv.Search(
            query=query,
            max_results=max_results,
            sort_by=arxiv.SortCriterion.SubmittedDate,
        )
        client = arxiv.Client()
        results = []
        for paper in client.results(search):
            results.append(
                f"- {paper.title} ({paper.published.date()})\n"
                f"  Authors: {', '.join(a.name for a in paper.authors[:3])}\n"
                f"  Link: {paper.entry_id}"
            )
        return "\n".join(results) if results else "No papers found."
    except Exception as e:
        return f"arXiv search failed: {e}"


@tool
def github_trending(language: str = "python", since: str = "daily") -> str:
    """Get trending GitHub repositories, optionally filtered by language.
    Use this when the user asks about trending/popular open-source projects.

    Args:
        language: Programming language to filter by (e.g. 'python', 'javascript').
                  Pass empty string for all languages.
        since: Time window - 'daily', 'weekly', or 'monthly'.
    """
    try:
        query = f"language:{language}" if language else ""
        url = "https://api.github.com/search/repositories"
        params = {
            "q": f"{query} pushed:>2024-01-01" if query else "pushed:>2024-01-01",
            "sort": "stars",
            "order": "desc",
            "per_page": 5,
        }
        resp = requests.get(url, params=params, timeout=10)
        resp.raise_for_status()
        items = resp.json().get("items", [])
        if not items:
            return "No trending repos found."
        formatted = []
        for repo in items:
            formatted.append(
                f"- {repo['full_name']} ({repo['stargazers_count']} stars)\n"
                f"  {repo.get('description', 'No description')}\n"
                f"  {repo['html_url']}"
            )
        return "\n".join(formatted)
    except Exception as e:
        return f"GitHub trending lookup failed: {e}"


@tool
def save_to_digest(title: str, content: str) -> str:
    """Save a finding or summary to the user's personal research digest file
    (digest.md) so they can review it later. Use this whenever you've found
    something worth remembering, or when the user asks you to save something.

    Args:
        title: A short heading for this entry.
        content: The content to save (summary, findings, links, etc.)
    """
    try:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
        entry = f"\n## {title}\n_{timestamp}_\n\n{content}\n"
        with open(NOTES_FILE, "a", encoding="utf-8") as f:
            f.write(entry)
        return f"Saved to digest.md under '{title}'."
    except Exception as e:
        return f"Failed to save: {e}"


ALL_TOOLS = [web_search, arxiv_search, github_trending, save_to_digest]