
import pytest

from app.retrieval import search

from app.vector_store.chroma_store import (
    store_chunks
)


@pytest.fixture
def indexed_database(tmp_path):

    chunks = [
        {
            "chunk_id": "password.txt:all:1",
            "content": "Reset your password.",
            "source": "password.txt",
            "file_type": ".txt",
            "page": None,
            "chunk_index": 1
        },
        {
            "chunk_id": "laptop.txt:all:1",
            "content": "Replace your laptop.",
            "source": "laptop.txt",
            "file_type": ".txt",
            "page": None,
            "chunk_index": 1
        }
    ]

    embeddings = [
        [1.0] + [0.0] * 383,
        [0.0, 1.0] + [0.0] * 382
    ]

    store_chunks(
        chunks,
        embeddings,
        tmp_path
    )

    return tmp_path


@pytest.fixture
def mock_query_embedding(monkeypatch):

    monkeypatch.setattr(
        search,
        "generate_embedding",
        lambda text: [1.0] + [0.0] * 383
    )


def test_empty_query():

    with pytest.raises(ValueError):

        search.search_documents("")


def test_invalid_top_k():

    with pytest.raises(ValueError):

        search.search_documents(
            "Password",
            top_k=0
        )


def test_empty_database(tmp_path):

    results = search.search_documents(
        "Password",
        database_path=tmp_path
    )

    assert results == []


def test_semantic_ranking(
    indexed_database,
    mock_query_embedding
):

    results = search.search_documents(
        "Password",
        top_k=2,
        database_path=indexed_database
    )

    assert results[0]["source"] == (
        "password.txt"
    )

    assert results[0]["similarity"] == (
        pytest.approx(1.0)
    )


def test_top_k_retrieval(
    indexed_database,
    mock_query_embedding
):

    results = search.search_documents(
        "Password",
        top_k=1,
        database_path=indexed_database
    )

    assert len(results) == 1


def test_metadata_filtering(
    indexed_database,
    mock_query_embedding
):

    results = search.search_documents(
        "Password",
        source="laptop.txt",
        database_path=indexed_database
    )

    assert len(results) == 1

    assert results[0]["source"] == (
        "laptop.txt"
    )


def test_top_k_exceeds_database_size(
    indexed_database,
    mock_query_embedding
):

    results = search.search_documents(
        "Password",
        top_k=10,
        database_path=indexed_database
    )

    assert len(results) == 2
