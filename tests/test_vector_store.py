
import pytest

from app.vector_store.chroma_store import (
    get_collection,
    store_chunks,
    count_chunks,
    remove_stale_chunks
)


@pytest.fixture
def sample_chunk():

    return {
        "chunk_id": "sample.txt:all:1",
        "content": "Password reset instructions.",
        "source": "sample.txt",
        "file_type": ".txt",
        "page": None,
        "chunk_index": 1
    }


@pytest.fixture
def sample_embedding():

    return [1.0] + [0.0] * 383


def test_create_collection(tmp_path):

    collection = get_collection(tmp_path)

    assert collection.name == (
        "enterprise_knowledge"
    )

    assert collection.count() == 0


def test_store_chunk(
    tmp_path,
    sample_chunk,
    sample_embedding
):

    result = store_chunks(
        [sample_chunk],
        [sample_embedding],
        tmp_path
    )

    assert result == 1

    assert count_chunks(tmp_path) == 1


def test_duplicate_prevention(
    tmp_path,
    sample_chunk,
    sample_embedding
):

    for _ in range(2):

        store_chunks(
            [sample_chunk],
            [sample_embedding],
            tmp_path
        )

    assert count_chunks(tmp_path) == 1


def test_invalid_embedding_dimension(
    tmp_path,
    sample_chunk
):

    with pytest.raises(ValueError):

        store_chunks(
            [sample_chunk],
            [[1.0, 2.0]],
            tmp_path
        )


def test_chunk_embedding_count_mismatch(
    tmp_path,
    sample_chunk
):

    with pytest.raises(ValueError):

        store_chunks(
            [sample_chunk],
            [],
            tmp_path
        )


def test_metadata_preservation(
    tmp_path,
    sample_chunk,
    sample_embedding
):

    store_chunks(
        [sample_chunk],
        [sample_embedding],
        tmp_path
    )

    collection = get_collection(tmp_path)

    result = collection.get(
        ids=[sample_chunk["chunk_id"]],
        include=["metadatas"]
    )

    assert result["metadatas"][0]["source"] == (
        "sample.txt"
    )

    assert result["metadatas"][0]["page"] == 0


def test_remove_stale_chunks(
    tmp_path,
    sample_chunk,
    sample_embedding
):

    store_chunks(
        [sample_chunk],
        [sample_embedding],
        tmp_path
    )

    removed = remove_stale_chunks(
        [],
        tmp_path
    )

    assert removed == 1

    assert count_chunks(tmp_path) == 0
