
import json

from pathlib import Path
from time import perf_counter
from statistics import mean

from app.embeddings.model import (
    get_embedding_model,
    generate_embedding
)

from app.retrieval.search import (
    search_documents
)


PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATASET_PATH = (
    PROJECT_ROOT
    / "data"
    / "evaluation"
    / "retrieval_dataset.json"
)


def evaluate_retrieval(
    top_k: int = 3
) -> dict:

    with DATASET_PATH.open(
        "r",
        encoding="utf-8"
    ) as file:

        dataset = json.load(file)

    if not dataset:

        raise ValueError(
            "Evaluation dataset is empty."
        )

    # Warm up the embedding model before benchmarking.

    get_embedding_model()

    generate_embedding(
        "EnterpriseAI warm-up query"
    )

    hits = 0

    reciprocal_ranks = []

    latencies = []

    print("=" * 50)
    print("EnterpriseAI - Retrieval Evaluation")
    print("=" * 50)

    for item in dataset:

        query = item["query"]

        expected_source = item["expected_source"]

        start_time = perf_counter()

        results = search_documents(
            query,
            top_k=top_k
        )

        latency = (
            perf_counter() - start_time
        )

        latencies.append(latency)

        relevant_rank = 0

        for rank, result in enumerate(
            results,
            start=1
        ):

            if result["source"] == expected_source:

                relevant_rank = rank

                break

        if relevant_rank > 0:

            hits += 1

            reciprocal_ranks.append(
                1 / relevant_rank
            )

            status = "PASS"

        else:

            reciprocal_ranks.append(0)

            status = "MISS"

        print(
            f"\n{item['id']} - {status}"
        )

        print(f"Query: {query}")

        print(
            f"Expected source: {expected_source}"
        )

        print(
            f"Relevant rank: {relevant_rank}"
        )

        print(
            f"Latency: {latency * 1000:.2f} ms"
        )

    total_queries = len(dataset)

    hit_rate = hits / total_queries

    mrr = mean(reciprocal_ranks)

    average_latency = mean(latencies) * 1000

    metrics = {
        "total_queries": total_queries,
        "top_k": top_k,
        "successful_queries": hits,
        "hit_rate": hit_rate,
        "mrr": mrr,
        "average_latency_ms": average_latency
    }

    print("\n" + "=" * 50)
    print("Evaluation Summary")
    print("=" * 50)

    print(f"Total queries: {total_queries}")

    print(f"Top-K: {top_k}")

    print(f"Successful queries: {hits}")

    print(
        f"Hit Rate@{top_k}: "
        f"{hit_rate * 100:.2f}%"
    )

    print(f"MRR@{top_k}: {mrr:.4f}")

    print(
        f"Average retrieval latency: "
        f"{average_latency:.2f} ms"
    )

    return metrics


if __name__ == "__main__":

    evaluate_retrieval()
