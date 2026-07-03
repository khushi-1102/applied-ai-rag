from langchain_huggingface import HuggingFaceEmbeddings

from app.config import settings


class EmbeddingModel:

    def __init__(self):

        self.embeddings = HuggingFaceEmbeddings(
            model_name=settings.EMBEDDING_MODEL
        )

    def get_embedding_model(self):

        return self.embeddings