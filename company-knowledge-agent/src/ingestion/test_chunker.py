
from src.ingestion.loader import load_pdf
from src.ingestion.processor import clean_documents
from src.ingestion.chunker import split_documents

documents = load_pdf(
    "data/documents/technova_employee_handbook.pdf"
)

cleaned_documents = clean_documents(documents)

chunks = split_documents(cleaned_documents)

print("Original pages:", len(documents))
print("Generated chunks:", len(chunks))

for chunk in chunks:
    print("\n--------------------")
    print("Source:", chunk["metadata"]["source"])
    print("Page:", chunk["metadata"]["page"])
    print("Chunk:", chunk["metadata"]["chunk_index"])
    print("Content:", chunk["content"])

