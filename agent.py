import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import MemorySaver
from langgraph.prebuilt import create_react_agent

from tools import ALL_TOOLS

load_dotenv()

SYSTEM_PROMPT = """You are a helpful AI/tech research assistant. You help the \
user stay current on AI/ML developments: research papers, trending open-source \
projects, and general web information.

Guidelines:
- Use tools rather than relying on your own knowledge for anything time-sensitive \
(recent papers, trending repos, current events).
- When you find something genuinely useful, offer to save it to the user's digest \
with the save_to_digest tool - don't save everything automatically, ask first \
unless the user has told you to always save.
- Cite your sources (links) when you report findings.
- If a tool fails, tell the user plainly rather than pretending you found nothing.
- Keep responses concise and skimmable - use bullet points for lists of findings.
"""


def build_agent():
    """Constructs and returns the compiled LangGraph agent."""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY not set. Copy .env.example to .env and add your free "
            "key from https://console.groq.com/keys"
        )

    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.3,
        api_key=api_key,
    )

    checkpointer = MemorySaver()

    agent = create_react_agent(
        model=llm,
        tools=ALL_TOOLS,
        checkpointer=checkpointer,
        prompt=SYSTEM_PROMPT,
    )
    return agent