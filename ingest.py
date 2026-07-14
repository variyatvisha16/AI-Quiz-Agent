from loaders.loader import load_document
from preprocessing.chunker import create_chunks
from embeddings.embedding import get_embedding_model
from vectorstore.pinecone_store import create_vectorstore


def main():

    print("=" * 60)
    print("📄 Document Ingestion")
    print("=" * 60)

    document_path = input("Enter document path: ").strip()

    docs = load_document(document_path)

    if len(docs) == 0:
        print("❌ No document loaded.")
        return

    chunks = create_chunks(docs)

    embeddings = get_embedding_model()

    create_vectorstore(
        chunks,
        embeddings
    )

    print("\n")
    print("✅ Document Stored Successfully in Pinecone")


if __name__ == "__main__":
    main()