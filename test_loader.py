from loaders.loader import load_document

docs = load_document("data/python.txt")

print("=" * 50)

print("Documents:", len(docs))

print("=" * 50)

print(docs[0].metadata)