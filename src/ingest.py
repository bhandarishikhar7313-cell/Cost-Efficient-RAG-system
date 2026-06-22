import chromadb
from sentence_transformers import SentenceTransformer

from config import (
    EMBEDDING_MODEL,
    COLLECTION_NAME,
    DB_PATH,
    tokenizer
)

from utils import (
    load_documents,
    chunk_text,
    get_file_hash
)

def ingest_document(
    doc,
    collection,
    model
):

    file_hash = get_file_hash(
        doc["path"]
    )

    existing = collection.get(
        where={
            "file_hash": file_hash
        }
    )

    if len(existing["ids"]) > 0:

        return {
            "status": "skipped",
            "file": doc["source"]
        }

    chunks = chunk_text(
        doc["text"]
    )
    max_tokens = max(
        len(tokenizer.encode(chunk))
        for chunk in chunks
    )
    print(
        f"{doc['source']} -> Max Tokens: {max_tokens}"
    )

    for idx, chunk in enumerate(chunks):

        embedding = model.encode(
            chunk
        ).tolist()

        collection.add(
            ids=[
                f"{file_hash}_{idx}"
            ],
            embeddings=[
                embedding
            ],
            documents=[
                chunk
            ],
            metadatas=[
                {
                    "source": doc["source"],
                    "chunk_id": idx,
                    "file_hash": file_hash
                }
            ]
        )

    return {
        "status": "ingested",
        "file": doc["source"],
        "chunks": len(chunks)
    }

def main():

    print("Loading embedding model...")
    model = SentenceTransformer(
        EMBEDDING_MODEL
    )

    print("Connecting to ChromaDB...")
    client = chromadb.PersistentClient(
        path=DB_PATH
    )

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME
    )

    docs = load_documents(
        "data/docs"
    )

    total_chunks = 0

    print("\nChunks Generated:")

    for doc in docs:

        result = ingest_document(
            doc,
            collection,
            model
        )

        print(result)

        if result["status"] == "ingested":

            total_chunks += result["chunks"]

    print(
        f"\nStored {total_chunks} chunks successfully."
    )

if __name__ == "__main__":
    main()
    