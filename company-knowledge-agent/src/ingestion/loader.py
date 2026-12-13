from pathlib import Path
from pypdf import PdfReader


def load_pdf(file_path: str) -> list[dict]:
    """
    get data from pdf
    """
    pdf_path = Path(file_path)
    
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF NOT FOUND: {file_path}")
    
    reader = PdfReader(pdf_path)
    documments = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        if text.strip():
            documments.append({
                "content": text,
                "metadata":{
                    "source": pdf_path.name,
                    "page": page_number
                }
            })

    return documments