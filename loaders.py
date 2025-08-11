# loaders.py
from pypdf import PdfReader
from docx import Document as DocxDocument

def load_txt(path: str) -> str:
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()

def load_pdf(path: str) -> str:
    reader = PdfReader(path)
    return "\n".join([page.extract_text() or "" for page in reader.pages])

def load_docx(path: str) -> str:
    doc = DocxDocument(path)
    return "\n".join([p.text for p in doc.paragraphs])

def load_file_to_text(path: str) -> str:
    lower = path.lower()
    if lower.endswith(".txt"):
        return load_txt(path)
    elif lower.endswith(".pdf"):
        return load_pdf(path)
    elif lower.endswith(".docx"):
        return load_docx(path)
    else:
        raise ValueError(f"Unsupported file type: {path}")
