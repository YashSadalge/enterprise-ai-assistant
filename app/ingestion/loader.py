from pathlib import Path

from docx import Document
from pypdf import PdfReader

SUPPORTED_EXTENSIONS = {".txt", ".pdf", ".docx"}


def load_txt(file_path: Path) -> list[dict]:

    content = file_path.read_text(encoding="utf-8-sig")

    return [
        {
            "content": content,
            "source": file_path.name,
            "file_type": ".txt",
            "page": None,
        }
    ]


def load_pdf(file_path: Path) -> list[dict]:

    reader = PdfReader(file_path)
    documents = []

    for page_number, page in enumerate(reader.pages, start=1):
        content = page.extract_text() or ""

        documents.append(
            {
                "content": content,
                "source": file_path.name,
                "file_type": ".pdf",
                "page": page_number,
            }
        )

    return documents


def load_docx(file_path: Path) -> list[dict]:

    document = Document(file_path)

    content = "\n".join(paragraph.text for paragraph in document.paragraphs)

    return [
        {
            "content": content,
            "source": file_path.name,
            "file_type": ".docx",
            "page": None,
        }
    ]


def load_document(file_path: str | Path) -> list[dict]:

    file_path = Path(file_path)

    if not file_path.is_file():
        raise FileNotFoundError(f"Document not found: {file_path}")

    extension = file_path.suffix.lower()

    if extension == ".txt":
        return load_txt(file_path)

    if extension == ".pdf":
        return load_pdf(file_path)

    if extension == ".docx":
        return load_docx(file_path)

    raise ValueError(f"Unsupported file type: {extension}")


def load_documents(directory: str | Path) -> list[dict]:

    directory = Path(directory)

    if not directory.is_dir():
        raise NotADirectoryError(f"Directory not found: {directory}")

    documents = []

    for file_path in sorted(directory.iterdir()):
        if file_path.is_file() and file_path.suffix.lower() in SUPPORTED_EXTENSIONS:
            documents.extend(load_document(file_path))

    return documents
