
from src.tools.document_search import search_company_documents


result = search_company_documents.invoke({
    "query": "How many annual leave days do employees receive?"
})

print(result)

