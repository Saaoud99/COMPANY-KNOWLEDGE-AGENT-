from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_documents(
    documents: list[dict],
    chunk_size: int = 500,
    chunk_overlap: int = 100
)-> list[dict]:

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", " ", ""]
    )

    chunks = []

    for document in documents:
        text_chunks = splitter.split_text(document["content"])

        for index, chunk in enumerate(text_chunks):
            chunks.append({
                "content": chunk,
                "metadata":{
                    **document["metadata"],
                    "chunk_index": index
                }
            })

    return chunks