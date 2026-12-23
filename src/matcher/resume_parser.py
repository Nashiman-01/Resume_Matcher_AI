
import re
from pathlib import Path

from pypdf import PdfReader
from docx import Document


def clean_text(text):
    """Normalize whitespace in extracted resume text."""
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_text_from_pdf(file_path):
    """Extract text from a PDF resume."""
    reader = PdfReader(str(file_path))

    if reader.is_encrypted:
        raise ValueError("This PDF is password-protected.")

    extracted_text = []

    for page in reader.pages:
        page_text = page.extract_text() or ""
        extracted_text.append(page_text)

    return clean_text(" ".join(extracted_text))


def extract_text_from_docx(file_path):
    """Extract text from a Word resume, including tables."""
    document = Document(str(file_path))

    extracted_text = []

    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            extracted_text.append(paragraph.text)

    for table in document.tables:
        for row in table.rows:
            for cell in row.cells:
                if cell.text.strip():
                    extracted_text.append(cell.text)

    return clean_text(" ".join(extracted_text))


def extract_resume_text(file_path):
    """Extract resume text based on its file extension."""
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Resume not found: {path}")

    extension = path.suffix.lower()

    if extension == ".pdf":
        return extract_text_from_pdf(path)

    if extension == ".docx":
        return extract_text_from_docx(path)

    raise ValueError(
        "Unsupported file format. Please upload a PDF or DOCX file."
    )
