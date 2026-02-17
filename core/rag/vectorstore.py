import os
from core.rag.embeddings import SimpleEmbedding


class VectorStore:
    def __init__(self):
        self.embedding = SimpleEmbedding()
        self.documents = self._load_documents()

    def _load_documents(self):
        file_path = "data/documents/profile.txt"

        if not os.path.exists(file_path):
            raise FileNotFoundError("profile.txt not found.")

        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()

        return text.split("\n\n")

    def search(self, query: str, top_k: int = 3):
        scored = [
            (doc, self.embedding.similarity(query, doc))
            for doc in self.documents
        ]

        scored.sort(key=lambda x: x[1], reverse=True)
        return [doc for doc, _ in scored[:top_k]]
