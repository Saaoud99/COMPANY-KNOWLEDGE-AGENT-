
from src.ingestion.loader import load_pdf
from src.ingestion.processor import clean_documents

documents = load_pdf(
    "data/documents/technova_employee_handbook.pdf"
)

cleaned_documents = clean_documents(documents)

print("Documents before cleaning:", len(documents))
print("Documents after cleaning:", len(cleaned_documents))

for document in cleaned_documents:
    print("\nPage:", document["metadata"]["page"])
    print("Content:", document["content"][:200])
