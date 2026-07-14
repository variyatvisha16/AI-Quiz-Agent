from loaders.loader import load_document

from preprocessing.chunker import create_chunks


docs = load_document("data/Python.pdf")

chunks = create_chunks(docs)

print("=" * 50)

print(chunks[0].page_content)

print("=" * 50)

print(chunks[0].metadata)