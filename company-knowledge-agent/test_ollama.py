
from langchain_ollama import ChatOllama, OllamaEmbeddings

# Test LLM
llm = ChatOllama(
    model="llama3.2",
    temperature=0
)

response = llm.invoke("Explain RAG in one simple sentence.")
print("LLM:", response.content)

# Test Embeddings
embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

vector = embeddings.embed_query("What is RAG?")
print("Embedding dimensions:", len(vector))

