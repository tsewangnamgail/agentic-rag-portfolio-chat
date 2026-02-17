from core.rag.vectorstore import VectorStore


class RAGRetriever:
    def __init__(self):
        self.vectorstore = VectorStore()

    def retrieve(self, query: str) -> str:
        results = self.vectorstore.search(query)
        return "\n\n".join(results)
