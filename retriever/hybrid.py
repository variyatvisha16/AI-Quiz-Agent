def hybrid_search(query, vectorstore, bm25_retriever):

    vector_results = vectorstore.similarity_search(
        query,
        k=5
    )

    bm25_results = bm25_retriever.invoke(query)

    documents = []

    seen = set()

    for doc in vector_results + bm25_results:

        content = doc.page_content

        if content not in seen:

            documents.append(doc)

            seen.add(content)

    print(f"✅ Retrieved {len(documents)} documents")

    return documents