import re

def clean_documents(documents: list[dict]) -> list[dict]:

    cleaned_documents = []
    for documment in documents:
        text = documment["content"]

        text = re.sub(r"[\t]+", " ", text)

        text = re.sub(r"\n{3,}", "\n\n", text)

        text = text.strip()

        if not text:
            continue

        cleaned_documents.append({
            "content": text,
            "metadata": documment["metadata"].copy()
        })

    return cleaned_documents