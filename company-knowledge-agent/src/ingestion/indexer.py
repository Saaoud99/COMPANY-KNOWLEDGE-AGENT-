from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma


def index_chunks(
    chunks: list[dict],
    persist_directory: str= "data/chroma_db",
    collection_name: str = "company_documents"
):
    if not chunks:
        raise ValueError("Chunks list is empty. Please provide valid chunks to index.")

    embeddings = OllamaEmbeddings(model="nomic-embed-text")

    vectore_store = Chroma(
        collection_name= collection_name,
        embedding_function= embeddings,
        persist_directory= persist_directory
    )

    texts = [chunk["content"] for chunk in chunks]
    metadatas = [chunk["metadata"] for chunk in chunks]

    ids = [
        f'{chunk["metadata"]["source"]}_'
        f'{chunk["metadata"]["page"]}_'
        f'{chunk["metadata"]["chunk_index"]}'
        for chunk in chunks
    ]

    

    vectore_store.add_texts(
        texts=texts,
        metadatas=metadatas,
        ids=ids
    )
    return vectore_store
