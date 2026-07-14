from loaders.loader import load_document

from preprocessing.chunker import create_chunks

from embeddings.embedding import get_embedding_model

from vectorstore.pinecone_store import create_vectorstore


docs = load_document("data/Python.pdf")

chunks = create_chunks(docs)

embeddings = get_embedding_model()

vectorstore = create_vectorstore(
    chunks,
    embeddings
)

print("✅ Pinecone Ready")