from langchain_text_splitters import RecursiveCharacterTextSplitter

from preprocessing.cleaner import clean_text


def create_chunks(documents):

    cleaned_documents = []

    for doc in documents:

        doc.page_content = clean_text(doc.page_content)

        cleaned_documents.append(doc)

    splitter = RecursiveCharacterTextSplitter(

        chunk_size=1000,

        chunk_overlap=200
    )

    chunks = splitter.split_documents(cleaned_documents)

    print(f"✅ Total Chunks Created : {len(chunks)}")

    return chunks