
from app.ingestion.pipeline import ingest_documents


def test_ingestion_pipeline(tmp_path):

    file_path = tmp_path / "sample.txt"

    file_path.write_text(
        "EnterpriseAI provides IT support. " * 100,
        encoding="utf-8"
    )

    chunks = ingest_documents(
        directory=tmp_path,
        chunk_size=100,
        chunk_overlap=20
    )

    assert len(chunks) > 1

    assert all(
        chunk["source"] == "sample.txt"
        for chunk in chunks
    )

    chunk_ids = [
        chunk["chunk_id"]
        for chunk in chunks
    ]

    assert len(chunk_ids) == len(set(chunk_ids))


def test_empty_directory(tmp_path):

    chunks = ingest_documents(tmp_path)

    assert chunks == []
