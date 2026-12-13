from src.ingestion.loader import load_pdf

documents = load_pdf(
    "data/documents/technova_employee_handbook.pdf"
)

print("Pages extracted:", len(documents))

for document in documents:
    print("\nSource:", document["metadata"]["source"])
    print("Page:", document["metadata"]["page"])
    print("Content:", document["content"][:200])
