import uuid

from langchain_core.messages import HumanMessage
from agent import build_agent

def main():
    agent = build_agent()

    thread_id = str(uuid.uuid4())
    config = {"configurable": {"thread_id": thread_id}}

    print("AI/Tech Research Agent — type 'exit' to quit\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ("exit", "quit"):
            break
        if not user_input:
            continue

        # stream=True lets you watch each step (tool calls, tool results,
        # final answer) as it happens - great for learning how the agent
        # is "thinking". Try switching to .invoke() later for just the
        # final answer.
        for event in agent.stream(
            {"messages": [HumanMessage(content=user_input)]},
            config=config,
            stream_mode="values",
        ):
            last_message = event["messages"][-1]
            last_message.pretty_print()

        print()


if __name__ == "__main__":
    main()