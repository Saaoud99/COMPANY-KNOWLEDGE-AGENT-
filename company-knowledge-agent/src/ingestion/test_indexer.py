
from src.ingestion.loader import load_pdf
from src.ingestion.processor import clean_documents
from src.ingestion.chunker import split_documents
from src.ingestion.indexer import index_chunks

# 1. Load PDF
documents = load_pdf(
    "data/documents/technova_employee_handbook.pdf"
)

# 2. Clean text
cleaned_documents = clean_documents(documents)

# 3. Split into chunks
chunks = split_documents(cleaned_documents)

# 4. Generate embeddings and store in ChromaDB
vector_store = index_chunks(chunks)

print("Chunks indexed:", len(chunks))

# 5. Test semantic search
results = vector_store.similarity_search(
    "How many annual leave days do employees receive?",
    k=2
)

print("\nSearch results:")

for result in results:
    print("\nContent:", result.page_content)
    print("Metadata:", result.metadata)


