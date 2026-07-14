from vectorstore.pinecone_store import load_vectorstore


class Retriever:

    def __init__(self, embeddings):

        self.vectorstore = load_vectorstore(embeddings)

    def retrieve(
        self,
        query,
        k=5,
        document_name=None
    ):

        if document_name:

            documents = self.vectorstore.similarity_search(
                query=query,
                k=k,
                filter={
                    "document_name": document_name
                }
            )

        else:

            documents = self.vectorstore.similarity_search(
                query=query,
                k=k
            )

        return documents