import re


def clean_text(text: str) -> str:
    """
    Clean extracted document text.
    """

    # Remove multiple spaces
    text = re.sub(r"\s+", " ", text)

    # Remove multiple blank lines
    text = re.sub(r"\n+", "\n", text)

    # Remove tabs
    text = text.replace("\t", " ")

    return text.strip()