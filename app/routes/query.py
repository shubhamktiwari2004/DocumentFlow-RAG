
from fastapi import APIRouter, HTTPException

from app.schemas.query_schema import (
    QueryRequest,
    QueryResponse,
    RetrievedChunk
)

from app.services.embedding_service import generate_query_embedding
from app.services.vector_store import search_similar_chunks
from app.services.llm_service import generate_answer

router = APIRouter()


@router.post("/query", response_model=QueryResponse)
async def query_documents(request: QueryRequest):

    try:
        # Step 1: Generate embedding for the question
        query_embedding = generate_query_embedding(
            request.question
        )

        # Step 2: Search ChromaDB
        search_results = search_similar_chunks(
            query_embedding=query_embedding,
            top_k=3,
            document_id=(
                str(request.document_id)
                if request.document_id is not None
                else None
            )
        )

        # Step 3: Extract retrieved documents and metadata
        documents = search_results["documents"][0]
        metadatas = search_results["metadatas"][0]
        distances = search_results["distances"][0]

        # Step 4: Prepare response chunks
        retrieved_chunks = []

        for document, metadata, distance in zip(
            documents,
            metadatas,
            distances
        ):
            retrieved_chunks.append(
                RetrievedChunk(
                    text=document,
                    metadata=metadata,
                    distance=distance
                )
            )

        # Step 5: Generate answer using Gemini
        if documents:
            answer = generate_answer(
                question=request.question,
                context=documents
            )
        else:
            answer = (
                "I couldn't find relevant information "
                "in the uploaded documents."
            )

        # Step 6: Return API response
        return QueryResponse(
            question=request.question,
            document_id=request.document_id,
            answer=answer,
            total_results=len(retrieved_chunks),
            results=retrieved_chunks
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Query failed: {str(error)}"
        )
