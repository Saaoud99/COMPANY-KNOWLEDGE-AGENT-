
from src.retrieval.retriever import retrieve_documents


query = "How many days can employees work remotely?"

results = retrieve_documents(query, k=3)

print(f"\nNumber of results: {len(results)}")

for index, document in enumerate(results, start=1):
    print(f"\n--- Result {index} ---")
    print("Content:", document.page_content)
    print("Metadata:", document.metadata)

