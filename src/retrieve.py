import chromadb
from sentence_transformers import SentenceTransformer

from src.config import (
    EMBEDDING_MODEL,
    COLLECTION_NAME,
    DB_PATH
)

model = SentenceTransformer(
    EMBEDDING_MODEL
)

client = chromadb.PersistentClient(
    path=DB_PATH
)

collection = client.get_collection(
    COLLECTION_NAME
)

def search(
    query,
    k=3
):

    query_embedding = model.encode(
        query
    ).tolist()

    results = collection.query(
        query_embeddings=[
            query_embedding
        ],
        n_results=k
    )

    return results

def main():
    query = "How much leave do new mothers get?"

    results = search(
        query=query,
        k=3
    )

    print("\nQUESTION:")
    print(query)

    print("\nRESULTS:")

    for i in range(len(results["documents"][0])):

        print("\n-------------------")
        print(f"Result {i + 1}")

        print("\nDocument:")
        print(results["documents"][0][i])

        print("\nMetadata:")
        print(results["metadatas"][0][i])

        print("\nDistance:")
        print(results["distances"][0][i])
 
if __name__ == "__main__":
    main()
    