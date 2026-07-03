from vector_db.chroma_store import get_vectorstore
from services.llm import llm


def format_source(metadata):
    source = metadata.get("source", "Unknown")

    if source.endswith(".pdf"):
        page = metadata.get("page", 0) + 1
        return f"{source} (Page {page})"

    return source


def query_rag(question: str, source_type: str = None):
    vectorstore = get_vectorstore()

    # Retrieve more documents first
    docs = vectorstore.similarity_search(question, k=10)

    # Filter documents by source type
    if source_type:
        source_type = source_type.lower()

        if source_type == "pdf":
            docs = [
                doc for doc in docs
                if doc.metadata.get("source", "").endswith(".pdf")
            ]

        elif source_type == "html":
            docs = [
                doc for doc in docs
                if doc.metadata.get("source", "").endswith(".html")
            ]

        elif source_type == "markdown":
            docs = [
                doc for doc in docs
                if doc.metadata.get("source", "").endswith(".md")
            ]

    # Keep only top 3 documents
    docs = docs[:3]

    if not docs:
        return {
            "answer": "I couldn't find relevant information in the uploaded documents.",
            "sources": [],
            "chunk_count": 0,
            "token_usage": {
                "input_tokens": 0,
                "output_tokens": 0,
                "total_tokens": 0
            }
        }

    context = "\n\n".join(doc.page_content for doc in docs)

    prompt = f"""
You are a helpful AI assistant.

Answer ONLY using the provided context.

If the answer is not present in the context, reply:
"I couldn't find relevant information in the uploaded documents."

Context:
{context}

Question:
{question}

Answer:
"""

    response = llm.invoke(prompt)

    sources = []

    for doc in docs:
        citation = format_source(doc.metadata)

        if citation not in sources:
            sources.append(citation)

    usage = getattr(response, "usage_metadata", {}) or {}

    return {
        "answer": response.content,
        "sources": sources,
        "chunk_count": len(docs),
        "token_usage": {
            "input_tokens": usage.get("input_tokens", 0),
            "output_tokens": usage.get("output_tokens", 0),
            "total_tokens": usage.get("total_tokens", 0),
        }
    }