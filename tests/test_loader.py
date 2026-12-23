
import pytest

from docx import Document
from pypdf import PdfWriter

from app.ingestion.loader import (
    load_document,
    load_documents
)


def test_load_txt(tmp_path):

    file_path = tmp_path / "sample.txt"

    file_path.write_text(
        "EnterpriseAI test document.",
        encoding="utf-8"
    )

    documents = load_document(file_path)

    assert len(documents) == 1

    assert documents[0]["content"] == (
        "EnterpriseAI test document."
    )

    assert documents[0]["source"] == "sample.txt"


def test_load_docx(tmp_path):

    file_path = tmp_path / "sample.docx"

    document = Document()
    document.add_paragraph("EnterpriseAI Word document.")
    document.save(file_path)

    documents = load_document(file_path)

    assert len(documents) == 1
    assert "EnterpriseAI Word document." in documents[0]["content"]


def test_load_pdf_metadata(tmp_path):

    file_path = tmp_path / "sample.pdf"

    writer = PdfWriter()
    writer.add_blank_page(width=612, height=792)

    with file_path.open("wb") as file:
        writer.write(file)

    documents = load_document(file_path)

    assert len(documents) == 1
    assert documents[0]["page"] == 1
    assert documents[0]["file_type"] == ".pdf"


def test_missing_document(tmp_path):

    with pytest.raises(FileNotFoundError):

        load_document(
            tmp_path / "missing.txt"
        )


def test_unsupported_file(tmp_path):

    file_path = tmp_path / "sample.csv"

    file_path.write_text(
        "name,department",
        encoding="utf-8"
    )

    with pytest.raises(ValueError):
        load_document(file_path)


def test_load_multiple_documents(tmp_path):

    for index in range(3):

        file_path = tmp_path / f"sample{index}.txt"

        file_path.write_text(
            "Test document",
            encoding="utf-8"
        )

    documents = load_documents(tmp_path)

    assert len(documents) == 3
