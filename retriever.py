import chromadb

from sentence_transformers import (
    SentenceTransformer
)

from reranker import (
    rerank_results
)

from logger import logger

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = (
    client.get_collection(
        "knowledge_base"
    )
)

def retrieve_context(
    query,
    category=None,
    top_k=5
):

    query_embedding = (
        model.encode(query)
        .tolist()
    )

    if category:

        results = (
            collection.query(
                query_embeddings=[
                    query_embedding
                ],

                n_results=top_k,

                where={
                    "category":
                    category
                }
            )
        )

    else:

        results = (
            collection.query(
                query_embeddings=[
                    query_embedding
                ],

                n_results=top_k
            )
        )

    documents = (
        results["documents"][0]
    )

    metadata = (
        results["metadatas"][0]
    )

    combined = []

    for doc, meta in zip(
        documents,
        metadata
    ):

        combined.append(
            {
                "document": doc,
                "source":
                meta["source"],
                "chunk":
                meta["chunk"]
            }
        )

    reranked = rerank_results(
        query,
        combined
    )

    logger.info(
        f"""
QUERY: {query}
RESULTS: {reranked}
"""
    )

    return reranked