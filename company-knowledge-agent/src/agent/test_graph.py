

from src.agent.graph import agent_graph

result = agent_graph.invoke({
    "messages": [
        ("user", "How many annual leave days do employees get?")
    ]
})

for message in result["messages"]:
    print("\n--------------------")
    print("Type:", message.type)
    print("Content:", message.content)

    if getattr(message, "tool_calls", None):
        print("Tool calls:", message.tool_calls)
