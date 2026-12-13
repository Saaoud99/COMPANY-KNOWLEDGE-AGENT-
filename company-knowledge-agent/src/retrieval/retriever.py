from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma



def get_retriever(
    persist_directory: str = "data/chroma_db",
    collection_name: str = "company_documents",
    k: int = 3
):
    embeddings = OllamaEmbeddings(model="nomic-embed-text")

    vectore_store = Chroma(
        collection_name=collection_name,
        embedding_function=embeddings,
        persist_directory=persist_directory
    )

    retriever = vectore_store.as_retriever(
        search_type = "similarity",
        search_kwargs = {"k": k}
    )

    return retriever

def retrieve_documents(query: str, k : int = 3) -> list:
    rertriever = get_retriever(k=k)
    results = rertriever.invoke(query)

    return results