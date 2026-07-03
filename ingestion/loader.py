from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    BSHTMLLoader,
    TextLoader
)


class DocumentLoader:

    def load_documents(self, folder_path: str):
        documents = []

        folder = Path(folder_path)

        for file in folder.rglob("*"):

            suffix = file.suffix.lower()

            if suffix == ".pdf":
                loader = PyPDFLoader(str(file))
                documents.extend(loader.load())

            elif suffix == ".html":
                loader = BSHTMLLoader(str(file))
                documents.extend(loader.load())

            elif suffix == ".md":
                loader = TextLoader(str(file), encoding="utf-8")
                documents.extend(loader.load())

        return documents