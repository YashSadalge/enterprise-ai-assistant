
import pytest

from app.ingestion.chunker import (
    fixed_size_chunking,
    chunk_documents
)


def test_fixed_size_chunking():

    result = fixed_size_chunking(
        "ABCDEFGHIJKLMNO",
        chunk_size=5,
        chunk_overlap=2
    )

    assert result == [
        "ABCDE",
        "DEFGH",
        "GHIJK",
        "JKLMN",
        "MNO"
    ]


def test_empty_text():

    result = fixed_size_chunking("")

    assert result == []


def test_invalid_overlap():

    with pytest.raises(ValueError):

        fixed_size_chunking(
            "EnterpriseAI",
            chunk_size=5,
            chunk_overlap=5
        )


def test_invalid_chunk_size():

    with pytest.raises(ValueError):

        fixed_size_chunking(
            "EnterpriseAI",
            chunk_size=0,
            chunk_overlap=0
        )


def test_recursive_chunking():

    documents = [{
        "content": "Enterprise AI support. " * 100,
        "source": "sample.txt",
        "file_type": ".txt",
        "page": None
    }]

    chunks = chunk_documents(
        documents,
        chunk_size=100,
        chunk_overlap=20
    )

    assert len(chunks) > 1

    assert all(
        len(chunk["content"]) <= 100
        for chunk in chunks
    )


def test_chunk_metadata():

    documents = [{
        "content": "EnterpriseAI support document.",
        "source": "sample.txt",
        "file_type": ".txt",
        "page": None
    }]

    chunks = chunk_documents(documents)

    assert chunks[0]["source"] == "sample.txt"

    assert chunks[0]["chunk_id"] == (
        "sample.txt:all:1"
    )

def test_text_shorter_than_chunk_size():

    result = fixed_size_chunking(
        "EnterpriseAI",
        chunk_size=100,
        chunk_overlap=20
    )

    assert result == ["EnterpriseAI"]