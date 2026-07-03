from time import perf_counter

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional

from services.rag_service import query_rag

router = APIRouter(tags=["RAG"])


class QueryRequest(BaseModel):
    question: str
    source_type: Optional[str] = None


@router.post("/query")
def query(request: QueryRequest):

    start = perf_counter()

    try:

        result = query_rag(
            request.question,
            request.source_type
        )

        latency = round((perf_counter() - start) * 1000, 2)

        return {
            "question": request.question,
            "source_type": request.source_type,
            "answer": result["answer"],
            "sources": result["sources"],
            "chunk_count": result["chunk_count"],
            "token_usage": result["token_usage"],
            "latency_ms": latency
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )