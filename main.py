import uuid

from langchain_core.messages import HumanMessage
from agent import build_agent

def main():
    agent = build_agent()
    
    