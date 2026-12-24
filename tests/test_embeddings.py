
import numpy as np
import pytest

from app.embeddings import model


class FakeTokenizer:

    def encode(self, text, **kwargs):

        return [1] * (len(text.split()) + 2)


class FakeModel:

    tokenizer = FakeTokenizer()

    max_seq_length = 256

    def encode(self, texts, **kwargs):

        vectors = np.zeros(
            (len(texts), 384),
            dtype=float
        )

        vectors[:, 0] = 1.0

        return vectors


@pytest.fixture
def fake_model(monkeypatch):

    monkeypatch.setattr(
        model,
        "get_embedding_model",
        lambda: FakeModel()
    )


def test_embedding_dimension(fake_model):

    vector = model.generate_embedding(
        "EnterpriseAI"
    )

    assert len(vector) == 384


def test_batch_embeddings(fake_model):

    vectors = model.generate_embeddings([
        "VPN support",
        "Password reset"
    ])

    assert len(vectors) == 2

    assert all(
        len(vector) == 384
        for vector in vectors
    )


def test_normalized_embedding(fake_model):

    vector = model.generate_embedding(
        "Technical support"
    )

    assert np.linalg.norm(
        vector
    ) == pytest.approx(1.0)


def test_empty_embedding_batch():

    assert model.generate_embeddings([]) == []


def test_invalid_embedding_input():

    with pytest.raises(ValueError):

        model.generate_embedding("   ")


def test_embedding_token_limit(fake_model):

    with pytest.raises(ValueError):

        model.generate_embedding(
            "word " * 300
        )


def test_unexpected_embedding_dimension(
    monkeypatch
):

    class InvalidModel(FakeModel):

        def encode(self, texts, **kwargs):

            return np.zeros(
                (len(texts), 10)
            )

    monkeypatch.setattr(
        model,
        "get_embedding_model",
        lambda: InvalidModel()
    )

    with pytest.raises(ValueError):

        model.generate_embedding("Test")
