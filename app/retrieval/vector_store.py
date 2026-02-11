from typing import List
import faiss
import numpy as np

from app.processing.metadata import ResearchDocument
from app.processing.cleaner import build_embedding_text
from app.embeddings.embedder import LocalEmbedder


class FaissVectorStore:
    def __init__(self):
        self.documents: List[ResearchDocument] = []
        self.embedder = LocalEmbedder()
        self.index = None

    def add_documents(self, docs: List[ResearchDocument]):
        texts = [build_embedding_text(doc) for doc in docs]
        embeddings = self.embedder.embed(texts)

        vectors = np.array(embeddings).astype("float32")

        if self.index is None:
            dimension = vectors.shape[1]
            self.index = faiss.IndexFlatIP(dimension)

        self.index.add(vectors)
        self.documents.extend(docs)

    def semantic_search(self, query: str, top_k: int = 3) -> List[ResearchDocument]:
        query_vector = np.array(
            self.embedder.embed([query])
        ).astype("float32")

        scores, indices = self.index.search(query_vector, top_k)

        results = [self.documents[i] for i in indices[0]]
        return results
