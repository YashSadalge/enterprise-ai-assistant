
from app.ingestion.preprocessor import (
    clean_text,
    preprocess_documents
)


def test_remove_extra_spaces():

    result = clean_text(
        "Hello    EnterpriseAI"
    )

    assert result == "Hello EnterpriseAI"


def test_remove_extra_newlines():

    result = clean_text(
        "Hello\n\n\n\nWorld"
    )

    assert result == "Hello\n\nWorld"


def test_remove_empty_documents():

    documents = [{
        "content": "   ",
        "source": "empty.txt"
    }]

    result = preprocess_documents(documents)

    assert result == []


def test_preserve_metadata():

    documents = [{
        "content": "Hello    World",
        "source": "sample.txt",
        "page": 1
    }]

    result = preprocess_documents(documents)

    assert result[0]["source"] == "sample.txt"
    assert result[0]["page"] == 1
    assert result[0]["content"] == "Hello World"
