from langchain_huggingface import HuggingFaceEmbeddings


def get_embedding_model():

    embeddings = HuggingFaceEmbeddings(
        model_name="intfloat/multilingual-e5-large",
        model_kwargs={
            "device": "cpu"
        },
        encode_kwargs={
            "normalize_embeddings": True
        }
    )

    print("✅ Embedding Model Loaded Successfully")

    return embeddings