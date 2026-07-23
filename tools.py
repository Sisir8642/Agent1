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
        