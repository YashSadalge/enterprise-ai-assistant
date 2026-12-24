
from functools import lru_cache

from sentence_transformers import SentenceTransformer


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

EMBEDDING_DIMENSION = 384


@lru_cache(maxsize=1)
def get_embedding_model():

    model = SentenceTransformer(
        MODEL_NAME,
        device="cpu"
    )

    return model


def generate_embeddings(
    texts: list[str]
) -> list[list[float]]:

    if not texts:
        return []

    if any(
        not isinstance(text, str) or not text.strip()
        for text in texts
    ):
        raise ValueError(
            "Embedding inputs must be non-empty strings."
        )

    model = get_embedding_model()

    for text in texts:

        token_ids = model.tokenizer.encode(
            text,
            add_special_tokens=True,
            truncation=False
        )

        if len(token_ids) > model.max_seq_length:

            raise ValueError(
                "Text exceeds the embedding model's "
                "maximum token length."
            )

    embeddings = model.encode(
        texts,
        batch_size=32,
        normalize_embeddings=True,
        convert_to_numpy=True,
        show_progress_bar=False
    )

    if embeddings.shape != (
        len(texts),
        EMBEDDING_DIMENSION
    ):
        raise ValueError(
            "Unexpected embedding dimensions."
        )

    return embeddings.tolist()


def generate_embedding(text: str) -> list[float]:

    return generate_embeddings([text])[0]
