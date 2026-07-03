from langchain_chroma import Chroma
from ingestion.embedder import EmbeddingModel

DB_PATH = "vector_db/chroma"

embedding_function = EmbeddingModel().get_embedding_model()


def get_vectorstore():
    return Chroma(
        persist_directory=DB_PATH,
        embedding_function=embedding_function
    )
