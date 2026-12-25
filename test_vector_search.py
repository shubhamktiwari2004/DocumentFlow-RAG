from app.services.embedding_service import generate_query_embedding
from app.services.vector_store import search_similar_chunks

question = "What technologies are mentioned in the resume?"

query_embedding = generate_query_embedding(question)

results = search_similar_chunks(
    query_embedding=query_embedding,
    top_k=3
)

print("SEARCH RESULTS:")

for i, document in enumerate(results["documents"][0]):
    print(f"\nResult {i + 1}")
    print("Text:", document)
    print("Metadata:", results["metadatas"][0][i])
    print("Distance:", results["distances"][0][i])
