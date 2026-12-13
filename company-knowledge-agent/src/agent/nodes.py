from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage

from langgraph.prebuilt import ToolNode

from src.agent.state import AgentState

from src.tools.document_search import search_company_documents

llm = ChatOllama(
    model = "llama3.2",
    temperature = 0
)


tools = [search_company_documents]

llm_with_tools = llm.bind_tools(tools)



def agent_node(state: AgentState):

    response = llm_with_tools.invoke(
        state["messages"]
    )

    return {"messages": [response]}



tool_node = ToolNode(tools=tools)