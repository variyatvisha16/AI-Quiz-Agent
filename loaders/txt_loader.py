from langchain_core.documents import Document


def load_txt(file_path: str):
    """
    Load TXT or Markdown file.
    """

    try:

        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read()

        documents = [
            Document(
                page_content=text,
                metadata={
                    "source": file_path,
                    "type": "text"
                }
            )
        ]

        print(f"✅ Loaded Text File: {file_path}")

        return documents

    except Exception as e:
        print(f"❌ Error loading text file: {e}")
        return []