
from langchain_ollama import ChatOllama

from src.tools.document_search import search_company_documents


llm = ChatOllama(
    model="llama3.2",
    temperature=0
)

llm_with_tools = llm.bind_tools(
    [search_company_documents]
)

response = llm_with_tools.invoke(
    "How many annual leave days do employees get? "
    "Use the search_company_documents tool."
)

print("Content:", response.content)
print("Tool calls:", response.tool_calls)
print("Invalid tool calls:", response.invalid_tool_calls)

