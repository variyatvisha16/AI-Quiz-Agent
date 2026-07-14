import os

from pinecone import Pinecone
from langchain_pinecone import PineconeVectorStore

from config.settings import settings
from utils.logger import logger


def create_vectorstore(chunks, embeddings):
    """
    Store document chunks in Pinecone.
    """

    pc = Pinecone(
        api_key=settings.PINECONE_API_KEY
    )

    indexes = [index["name"] for index in pc.list_indexes()]

    if settings.PINECONE_INDEX_NAME not in indexes:
        raise Exception(
            f"Pinecone Index '{settings.PINECONE_INDEX_NAME}' does not exist."
        )

    vectorstore = PineconeVectorStore.from_documents(
        documents=chunks,
        embedding=embeddings,
        index_name=settings.PINECONE_INDEX_NAME
    )

    logger.info("Documents stored successfully in Pinecone.")

    return vectorstore


def load_vectorstore(embeddings):
    """
    Load existing Pinecone VectorStore.
    """

    vectorstore = PineconeVectorStore(
        index_name=settings.PINECONE_INDEX_NAME,
        embedding=embeddings
    )

    logger.info("Existing Pinecone VectorStore Loaded.")

    return vectorstore