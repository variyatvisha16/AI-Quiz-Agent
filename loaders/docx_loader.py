from docx import Document
from langchain_core.documents import Document as LangDocument


def load_docx(file_path: str):
    """
    Load a DOCX file and return a list of LangChain Document objects.
    """

    try:
        doc = Document(file_path)

        text = ""

        for paragraph in doc.paragraphs:
            if paragraph.text.strip():
                text += paragraph.text + "\n"

        documents = [
            LangDocument(
                page_content=text,
                metadata={
                    "source": file_path,
                    "type": "docx"
                }
            )
        ]

        print(f"✅ Loaded DOCX: {file_path}")

        return documents

    except Exception as e:
        print(f"❌ Error loading DOCX: {e}")
        return []