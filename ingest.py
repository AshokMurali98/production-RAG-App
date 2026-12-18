import os

import chromadb

from sentence_transformers import (
    SentenceTransformer
)

from chunker import chunk_text

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = (
    client.get_or_create_collection(
        "knowledge_base"
    )
)


def ingest_documents():

    folder = "knowledge"

    doc_id = 0

    for filename in os.listdir(folder):

        path = os.path.join(
            folder,
            filename
        )

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as file:

            document = file.read()

        chunks = chunk_text(
            document
        )

        for index, chunk in enumerate(chunks):

            embedding = (
                model.encode(chunk)
                .tolist()
            )

            collection.add(
                ids=[
                    str(doc_id)
                ],

                documents=[
                    chunk
                ],

                embeddings=[
                    embedding
                ],

                metadatas=[
                    {
                        "source":
                        filename,

                        "chunk":
                        index,

                        "category":
                        filename.replace(
                            ".txt",
                            ""
                        )
                    }
                ]
            )

            doc_id += 1


if __name__ == "__main__":

    ingest_documents()

    print("Ingestion Complete")