import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

class Settings:
    APP_NAME = "Applied AI/ML Assignment"

    GROQ_API_KEY = os.getenv("GROQ_API_KEY")

    CHROMA_DB_PATH = os.getenv("CHROMA_DB_PATH", "./vector_db")

    EMBEDDING_MODEL = os.getenv(
        "EMBEDDING_MODEL",
        "BAAI/bge-small-en-v1.5"
    )

    LLM_MODEL = os.getenv(
        "LLM_MODEL",
        "llama-3.3-70b-versatile"
    )

    CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 500))

    CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 100))

    TOP_K = int(os.getenv("TOP_K", 5))


settings = Settings()