
import pytest
from docx import Document

from matcher.resume_parser import (
    clean_text,
    extract_resume_text,
    extract_text_from_docx,
)


def test_clean_text():
    result = clean_text("  Python    SQL\n FastAPI  ")
    assert result == "Python SQL FastAPI"


def test_extract_text_from_docx(tmp_path):
    file_path = tmp_path / "sample_resume.docx"

    document = Document()
    document.add_paragraph("Candidate Name")
    document.add_paragraph("Python, SQL and FastAPI")

    document.save(file_path)

    result = extract_text_from_docx(file_path)

    assert "Candidate Name" in result
    assert "Python, SQL and FastAPI" in result


def test_extract_text_from_docx_includes_tables(tmp_path):
    file_path = tmp_path / "table_resume.docx"

    document = Document()
    table = document.add_table(rows=1, cols=1)
    table.cell(0, 0).text = "Machine Learning"

    document.save(file_path)

    result = extract_text_from_docx(file_path)

    assert "Machine Learning" in result


def test_missing_resume_file():
    with pytest.raises(FileNotFoundError):
        extract_resume_text("missing_resume.docx")


def test_unsupported_file_format(tmp_path):
    file_path = tmp_path / "resume.txt"
    file_path.write_text("Sample resume")

    with pytest.raises(ValueError):
        extract_resume_text(file_path)
