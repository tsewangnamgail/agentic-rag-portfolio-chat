from langchain.tools import tool
from core.rag.retriever import RAGRetriever

retriever = RAGRetriever()


@tool
def portfolio_rag(query: str) -> str:
    """
    Use this tool when the question is about
    Tsewang's skills, projects, education, experience, or background.
    """
    return retriever.retrieve(query)
