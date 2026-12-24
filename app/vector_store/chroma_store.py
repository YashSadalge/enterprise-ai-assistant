
from pathlib import Path

import chromadb

from app.embeddings.model import (
    MODEL_NAME,
    EMBEDDING_DIMENSION
)


PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATABASE_PATH = PROJECT_ROOT / "data" / "chroma_db"

COLLECTION_NAME = "enterprise_knowledge"


def get_collection(
    database_path: str | Path = DATABASE_PATH
):

    client = chromadb.PersistentClient(
        path=str(database_path)
    )

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=None,
        metadata={
            "hnsw:space": "cosine",
            "embedding_model": MODEL_NAME,
            "embedding_dimension": EMBEDDING_DIMENSION
        }
    )

    metadata = collection.metadata or {}

    if metadata.get("embedding_model") != MODEL_NAME:

        raise ValueError(
            "Collection embedding model mismatch."
        )

    if metadata.get(
        "embedding_dimension"
    ) != EMBEDDING_DIMENSION:

        raise ValueError(
            "Collection embedding dimension mismatch."
        )

    return collection


def store_chunks(
    chunks: list[dict],
    embeddings: list[list[float]],
    database_path: str | Path = DATABASE_PATH
) -> int:

    if len(chunks) != len(embeddings):

        raise ValueError(
            "Chunk and embedding counts must match."
        )

    if not chunks:
        return 0

    if any(
        len(vector) != EMBEDDING_DIMENSION
        for vector in embeddings
    ):

        raise ValueError(
            "Invalid embedding dimension."
        )

    ids = [
        chunk["chunk_id"]
        for chunk in chunks
    ]

    if len(ids) != len(set(ids)):

        raise ValueError(
            "Duplicate chunk IDs detected."
        )

    documents = [
        chunk["content"]
        for chunk in chunks
    ]

    metadatas = []

    for chunk in chunks:

        metadata = {
            "source": chunk["source"],
            "file_type": chunk["file_type"],
            "chunk_index": chunk["chunk_index"],
            "page": (
                chunk["page"]
                if chunk["page"] is not None
                else 0
            )
        }

        metadatas.append(metadata)

    collection = get_collection(database_path)

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return len(ids)


def count_chunks(
    database_path: str | Path = DATABASE_PATH
) -> int:

    collection = get_collection(database_path)

    return collection.count()


def remove_stale_chunks(
    active_ids: list[str],
    database_path: str | Path = DATABASE_PATH
) -> int:

    collection = get_collection(database_path)

    existing_ids = collection.get(
        include=[]
    )["ids"]

    stale_ids = list(
        set(existing_ids) - set(active_ids)
    )

    if stale_ids:

        collection.delete(ids=stale_ids)

    return len(stale_ids)
