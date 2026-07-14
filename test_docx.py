from loaders.docx_loader import load_docx

docs = load_docx("data/python.docx")

print("=" * 50)

print("Total Documents:", len(docs))

print("=" * 50)

if docs:
    print(docs[0].page_content[:500])

    print("=" * 50)

    print(docs[0].metadata)