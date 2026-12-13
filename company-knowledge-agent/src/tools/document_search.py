from langchain_core.tools import tool

from src.retrieval.retriever import retrieve_documents


@tool
def search_company_documents(query: str) -> str:
     
    """
    Search internal company documents to answer questions
    about company policies, working hours, annual leave,
    remote work, benefits, and IT security.
    """

    documents = retrieve_documents(query, k=3)

    if not documents:
        return "No relevant documents found."


    results = []

    for index, document in enumerate(documents, start=1):
        source = document.metadata.get("source", "Unknown source")
        page = document.metadata.get("page", "Unknown page")

        results.append(
            f"Result {index}:\n"
            f"Source: {source}\n"
            f"Page: {page}\n"
            f"Content: {document.page_content}\n"
        )

    return "\n\n".join(results)

    
