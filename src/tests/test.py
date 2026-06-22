import chromadb

print("Version:", chromadb.__version__)

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="test_collection"
)

collection.add(
    ids=["1"],
    documents=["Hello ChromaDB"]
)

print(collection.count())
print("Success!")