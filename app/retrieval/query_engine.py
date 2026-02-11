from typing import List
from app.processing.metadata import ResearchDocument


class SimpleQueryEngine:
    def __init__(self, documents: List[ResearchDocument]):
        self.documents = documents

    def keyword_search(self, query: str) -> List[ResearchDocument]:
        query_lower = query.lower()

        results = []
        for doc in self.documents:
            if query_lower in doc.title.lower() or query_lower in doc.summary.lower():
                results.append(doc)

        return results
