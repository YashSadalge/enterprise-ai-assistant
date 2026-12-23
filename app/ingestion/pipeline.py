from pathlib import Path
from time import perf_counter

from app.ingestion.chunker import (
    DEFAULT_CHUNK_OVERLAP,
    DEFAULT_CHUNK_SIZE,
    chunk_documents,
)
from app.ingestion.loader import load_documents
from app.ingestion.preprocessor import preprocess_documents

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DOCUMENT_DIRECTORY = PROJECT_ROOT / "data" / "documents"


def ingest_documents(
    directory: str | Path = DOCUMENT_DIRECTORY,
    chunk_size: int = DEFAULT_CHUNK_SIZE,
    chunk_overlap: int = DEFAULT_CHUNK_OVERLAP,
) -> list[dict]:

    start_time = perf_counter()

    documents = load_documents(directory)

    cleaned_documents = preprocess_documents(documents)

    chunks = chunk_documents(cleaned_documents, chunk_size, chunk_overlap)

    elapsed_time = perf_counter() - start_time

    unique_sources = {document["source"] for document in documents}

    total_characters = sum(len(chunk["content"]) for chunk in chunks)

    print("\n" + "=" * 50)
    print("EnterpriseAI - Document Ingestion")
    print("=" * 50)

    print(f"Source files: {len(unique_sources)}")
    print(f"Loaded records: {len(documents)}")
    print(f"Cleaned records: {len(cleaned_documents)}")
    print(f"Generated chunks: {len(chunks)}")
    print(f"Chunk characters: {total_characters}")
    print(f"Processing time: {elapsed_time:.4f} seconds")

    if chunks:
        average_size = total_characters / len(chunks)

        print(f"Average chunk size: {average_size:.2f}")
        print("\nFirst chunk preview:")
        print("-" * 50)
        print(f"Chunk ID: {chunks[0]['chunk_id']}")
        print(f"Source: {chunks[0]['source']}")
        print(chunks[0]["content"][:300])

    return chunks


if __name__ == "__main__":
    try:
        ingest_documents()

    except Exception as error:  # noqa: BLE001
        print(f"Document ingestion failed: {error}")
        raise SystemExit(1)
