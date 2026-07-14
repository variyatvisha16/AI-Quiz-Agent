from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document


def load_pdf(pdf_path: str) -> list[Document]:
    """
    Load a PDF document and return a list of LangChain Document objects.
    """

    try:
        loader = PyPDFLoader(pdf_path)
        documents = loader.load()

        print(f"✅ Loaded {len(documents)} pages from {pdf_path}")

        return documents

    except Exception as e:
        print(f"❌ Error loading PDF: {e}")
        return []