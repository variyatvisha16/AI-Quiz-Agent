from embeddings.embedding import get_embedding_model
from retriever.retriever import Retriever

embeddings = get_embedding_model()

retriever = Retriever(embeddings)

docs = retriever.retrieve(
    "Python Functions",
    k=3
)

print("=" * 60)

for i, doc in enumerate(docs, start=1):

    print(f"\nDocument {i}\n")

    print(doc.page_content[:500])