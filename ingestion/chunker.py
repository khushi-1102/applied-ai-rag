from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.config import settings


class DocumentChunker:

    def __init__(self):

        self.text_splitter = RecursiveCharacterTextSplitter(

            chunk_size=settings.CHUNK_SIZE,

            chunk_overlap=settings.CHUNK_OVERLAP,

            separators=["\n\n", "\n", ".", " ", ""]
        )

    def split_documents(self, documents):

        return self.text_splitter.split_documents(documents)