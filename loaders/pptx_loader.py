from pptx import Presentation
from langchain_core.documents import Document


def load_pptx(file_path: str):
    """
    Load a PPTX file and return LangChain Document objects.
    """

    try:
        presentation = Presentation(file_path)

        documents = []

        for slide_number, slide in enumerate(presentation.slides, start=1):

            slide_text = ""

            for shape in slide.shapes:
                if hasattr(shape, "text"):
                    slide_text += shape.text + "\n"

            if slide_text.strip():
                documents.append(
                    Document(
                        page_content=slide_text,
                        metadata={
                            "source": file_path,
                            "slide": slide_number,
                            "type": "pptx"
                        }
                    )
                )

        print(f"✅ Loaded {len(documents)} slides from {file_path}")

        return documents

    except Exception as e:
        print(f"❌ Error loading PPTX: {e}")
        return []