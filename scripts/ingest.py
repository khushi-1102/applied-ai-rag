from ingestion.loader import DocumentLoader
from ingestion.chunker import DocumentChunker
from vector_db.chroma_store import get_vectorstore


def ingest():
    loader = DocumentLoader()

    documents = []

    documents.extend(loader.load_documents("data/pdf"))
    documents.extend(loader.load_documents("data/html"))
    documents.extend(loader.load_documents("data/markdown"))

    print(f"Loaded {len(documents)} documents")

    chunker = DocumentChunker()

    chunks = chunker.split_documents(documents)

    print(f"Created {len(chunks)} chunks")

    vectorstore = get_vectorstore()

    # Delete old collection before re-ingesting
    try:
        vectorstore.delete_collection()
        print("Existing collection deleted.")
        vectorstore = get_vectorstore()
    except Exception:
        print("No existing collection found. Creating a new one.")

    vectorstore.add_documents(chunks)

    print(f"Stored {len(chunks)} chunks successfully in ChromaDB")


if __name__ == "__main__":
    ingest()