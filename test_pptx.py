from loaders.pptx_loader import load_pptx

docs = load_pptx("data/Python.pptx")

print("=" * 50)
print("Slides:", len(docs))
print("=" * 50)

print(docs[0].page_content)

print("=" * 50)

print(docs[0].metadata)