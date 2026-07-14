import os

from loaders.pdf_loader import load_pdf
from loaders.docx_loader import load_docx
from loaders.pptx_loader import load_pptx
from loaders.txt_loader import load_txt


def load_document(file_path: str):

    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".pdf":
        docs = load_pdf(file_path)

    elif extension == ".docx":
        docs = load_docx(file_path)

    elif extension == ".pptx":
        docs = load_pptx(file_path)

    elif extension in [".txt", ".md"]:
        docs = load_txt(file_path)

    else:
        raise ValueError(
            f"Unsupported file format: {extension}"
        )

    document_name = os.path.basename(file_path)

    for doc in docs:
        doc.metadata["document_name"] = document_name

    return docs