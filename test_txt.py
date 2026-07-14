from loaders.txt_loader import load_txt

docs = load_txt("data/Python.txt")

print(docs[0].page_content[:500])
print(docs[0].metadata)