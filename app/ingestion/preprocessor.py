import re


def clean_text(text: str) -> str:

    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    text = re.sub(r"[ \t]+", " ", text)

    text = re.sub(r"\n[ \t]+\n", "\n\n", text)

    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


def preprocess_documents(documents: list[dict]) -> list[dict]:

    cleaned_documents = []

    for document in documents:
        cleaned_content = clean_text(document["content"])

        if cleaned_content:
            cleaned_document = {**document, "content": cleaned_content}

            cleaned_documents.append(cleaned_document)

    return cleaned_documents
