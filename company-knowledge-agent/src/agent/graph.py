from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import tools_condition

from src.agent.nodes import agent_node, tool_node
from src.agent.state import AgentState


builder = StateGraph(AgentState)

builder.add_node("agent", agent_node)
builder.add_node("tools", tool_node)

builder.add_edge(START, "agent")


builder.add_conditional_edges(
    "agent",
    tools_condition,
    {
        "tools": "tools",
        END: END
    }
)

builder.add_edge("tools", "agent")

agent_graph = builder.compile()
