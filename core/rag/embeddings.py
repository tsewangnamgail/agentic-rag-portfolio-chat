import numpy as np


class SimpleEmbedding:
    def similarity(self, query: str, text: str) -> float:
        query_words = set(query.lower().split())
        text_words = set(text.lower().split())
        return len(query_words & text_words)
