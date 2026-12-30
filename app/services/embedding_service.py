from fastembed import TextEmbedding
from app.schemas.chunk_schema import DocumentChunk

model = TextEmbedding(
    model_name="BAAI/bge-small-en-v1.5"
)


def generate_embeddings(chunks: list[DocumentChunk]) -> list[list[float]]:

    texts = [
        f"Section: {chunk.section}\n\n{chunk.text}"
        if chunk.section
        else chunk.text
        for chunk in chunks
    ]

    embeddings = model.embed(texts)

    return [
        embedding.tolist()
        for embedding in embeddings
    ]


def generate_query_embedding(question: str) -> list[float]:
    embedding = next(model.query_embed(question))
    return embedding.tolist()
