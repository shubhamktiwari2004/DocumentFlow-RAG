from app.services.embedding_service import generate_query_embedding

question = "What technologies are mentioned in the resume?"

embedding = generate_query_embedding(question)

print("Embedding dimensions:", len(embedding))
print("First 5 values:", embedding[:5])
