from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

embedding = model.encode(
    "Employees receive 26 weeks maternity leave."
)

print(type(embedding))
print(embedding.shape)