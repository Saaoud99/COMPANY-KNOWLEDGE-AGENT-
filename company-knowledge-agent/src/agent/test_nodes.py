
from src.agent.nodes import agent_node
from src.agent.state import AgentState


state = AgentState(
    messages=[
        ("user", "How many annual leave days do employees get?")
    ]
)

result = agent_node(state)

response = result["messages"][-1]

print("Agent response:")
print(response)

print("\nTool calls:")
print(response.tool_calls)
