
from langchain_ollama import ChatOllama
from langchain_core.tools import tool


@tool
def get_weather(city: str) -> str:
    """Get the weather information for a city."""
    return f"Weather information for {city}"


llm = ChatOllama(
    model="llama3.2",
    temperature=0
)

llm_with_tools = llm.bind_tools([get_weather])

response = llm_with_tools.invoke(
    "What is the weather in Paris? Use the get_weather tool."
)

print("Content:", response.content)
print("Tool calls:", response.tool_calls)
print("Invalid tool calls:", response.invalid_tool_calls)

