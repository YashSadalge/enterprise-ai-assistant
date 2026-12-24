
from pathlib import Path
from time import perf_counter

from app.ingestion.pipeline import (
    ingest_documents,
    DOCUMENT_DIRECTORY
)

from app.embeddings.model import (
    generate_embeddings,
    get_embedding_model
)

from app.vector_store.chroma_store import (
    DATABASE_PATH,
    store_chunks,
    count_chunks,
    remove_stale_chunks
)


INDEX_CHUNK_SIZE = 500

INDEX_CHUNK_OVERLAP = 50


def index_documents(
    directory: str | Path = DOCUMENT_DIRECTORY,
    database_path: str | Path = DATABASE_PATH
) -> dict:

    total_start = perf_counter()

    chunks = ingest_documents(
        directory=directory,
        chunk_size=INDEX_CHUNK_SIZE,
        chunk_overlap=INDEX_CHUNK_OVERLAP
    )

    if not chunks:

        raise ValueError(
            "No document chunks available for indexing."
        )

    texts = [
        chunk["content"]
        for chunk in chunks
    ]

    model_start = perf_counter()

    get_embedding_model()

    model_time = perf_counter() - model_start

    embedding_start = perf_counter()

    embeddings = generate_embeddings(texts)

    embedding_time = (
        perf_counter() - embedding_start
    )

    storage_start = perf_counter()

    indexed_count = store_chunks(
        chunks,
        embeddings,
        database_path
    )

    removed_count = remove_stale_chunks(
        [
            chunk["chunk_id"]
            for chunk in chunks
        ],
        database_path
    )

    storage_time = (
        perf_counter() - storage_start
    )

    total_time = perf_counter() - total_start

    metrics = {
        "indexed_chunks": indexed_count,
        "database_records": count_chunks(
            database_path
        ),
        "removed_stale_chunks": removed_count,
        "model_initialization_seconds": model_time,
        "embedding_seconds": embedding_time,
        "storage_seconds": storage_time,
        "total_seconds": total_time
    }

    print("\n" + "=" * 50)
    print("EnterpriseAI - Document Indexing")
    print("=" * 50)

    print(f"Indexed chunks: {indexed_count}")

    print(
        f"Database records: "
        f"{metrics['database_records']}"
    )

    print(f"Removed stale chunks: {removed_count}")

    print(
        f"Model initialization time: "
        f"{model_time:.4f} seconds"
    )

    print(
        f"Embedding generation time: "
        f"{embedding_time:.4f} seconds"
    )

    print(
        f"Vector storage time: "
        f"{storage_time:.4f} seconds"
    )

    print(
        f"Total indexing time: "
        f"{total_time:.4f} seconds"
    )

    return metrics


if __name__ == "__main__":

    try:

        index_documents()

    except Exception as error:

        print(f"Indexing failed: {error}")

        raise SystemExit(1)
