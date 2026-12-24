
from pathlib import Path
from time import perf_counter

from app.embeddings.model import (
    generate_embedding
)

from app.vector_store.chroma_store import (
    DATABASE_PATH,
    get_collection
)


DEFAULT_TOP_K = 3


def search_documents(
    query: str,
    top_k: int = DEFAULT_TOP_K,
    source: str | None = None,
    database_path: str | Path = DATABASE_PATH
) -> list[dict]:

    if not isinstance(query, str) or not query.strip():

        raise ValueError(
            "Search query cannot be empty."
        )

    if top_k <= 0:

        raise ValueError(
            "top_k must be greater than zero."
        )

    collection = get_collection(database_path)

    if collection.count() == 0:

        return []

    query_embedding = generate_embedding(
        query.strip()
    )

    query_parameters = {
        "query_embeddings": [query_embedding],
        "n_results": min(
            top_k,
            collection.count()
        ),
        "include": [
            "documents",
            "metadatas",
            "distances"
        ]
    }

    if source:

        query_parameters["where"] = {
            "source": source
        }

    results = collection.query(
        **query_parameters
    )

    retrieved_documents = []

    for index, chunk_id in enumerate(
        results["ids"][0]
    ):

        metadata = results["metadatas"][0][index]

        distance = float(
            results["distances"][0][index]
        )

        retrieved_documents.append({
            "chunk_id": chunk_id,
            "content": results["documents"][0][index],
            "source": metadata["source"],
            "file_type": metadata["file_type"],
            "page": metadata["page"],
            "chunk_index": metadata["chunk_index"],
            "distance": distance,
            "similarity": 1 - distance
        })

    return retrieved_documents


def main():

    print("=" * 50)
    print("EnterpriseAI - Semantic Search")
    print("=" * 50)

    print("Enter a question or type exit to quit.")

    while True:

        query = input("\nSearch: ").strip()

        if query.lower() in ("exit", "quit"):

            break

        if not query:

            print("Please enter a valid query.")

            continue

        try:

            start_time = perf_counter()

            results = search_documents(query)

            elapsed_time = (
                perf_counter() - start_time
            )

            if not results:

                print(
                    "No documents available. "
                    "Run the indexing pipeline first."
                )

                continue

            print(
                f"\nRetrieved {len(results)} chunks "
                f"in {elapsed_time:.4f} seconds."
            )

            for rank, result in enumerate(
                results,
                start=1
            ):

                print("\n" + "-" * 50)

                print(f"Rank: {rank}")

                print(
                    f"Source: {result['source']}"
                )

                print(
                    f"Chunk ID: {result['chunk_id']}"
                )

                print(
                    f"Similarity: "
                    f"{result['similarity']:.4f}"
                )

                if result["page"] > 0:

                    print(
                        f"Page: {result['page']}"
                    )

                print("\n" + result["content"])

        except Exception as error:

            print(f"Search failed: {error}")


if __name__ == "__main__":

    main()
