import chromadb
from app.core.config import CHROMA_DB_DIR
from app.schemas.chunk_schema import DocumentChunk

client = chromadb.PersistentClient(
    path=str(CHROMA_DB_DIR)
)

collection = client.get_or_create_collection(
    name="documentflow",
    metadata={"hnsw:space": "cosine"}
)


def store_embeddings(chunks: list[DocumentChunk], embeddings: list[list[float]]):
    if len(chunks) != len(embeddings):
        raise ValueError("Chunks and embeddings count mismatch")

    collection.add(
        ids=[
            str(chunk.chunk_id)
            for chunk in chunks
        ],
        embeddings=embeddings,
        documents=[
            chunk.text
            for chunk in chunks
        ],
        metadatas=[
            {
                "document_id": str(chunk.document_id),
                "chunk_index": chunk.chunk_index,
                "source_filename": chunk.source_filename,
                "section": chunk.section or "Uncategorized",
                "page_number": chunk.page_number or 0,
                "paragraph_number": chunk.paragraph_number or 0,
                "table_number": chunk.table_number or 0
            }
            for chunk in chunks
        ]
    )

    return collection.count()


def search_similar_chunks(
        query_embedding: list[float],
        top_k: int = 3
):
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
        include=["documents", "metadatas", "distances"]
    )

    return results


def delete_all_records():
    all_records = collection.get()

    if all_records["ids"]:
        collection.delete(
            ids=all_records["ids"]
        )

    return collection.count()
