import requests
import xml.etree.ElementTree as ET
from app.processing.metadata import normalize_arxiv_paper
from app.retrieval.vector_store import FaissVectorStore
from app.retrieval.query_engine import SimpleQueryEngine


ARXIV_API_URL = "http://export.arxiv.org/api/query"


def fetch_rag_papers(max_results: int = 5):
    query = 'all:"retrieval augmented generation" OR all:"RAG LLM"'
    
    params = {
        "search_query": query,
        "start": 0,
        "max_results": max_results,
        "sortBy": "submittedDate",
        "sortOrder": "descending",
    }

    response = requests.get(ARXIV_API_URL, params=params)
    response.raise_for_status()

    root = ET.fromstring(response.text)

    namespace = {"atom": "http://www.w3.org/2005/Atom"}

    papers = []

    for entry in root.findall("atom:entry", namespace):
        title = entry.find("atom:title", namespace).text.strip()
        summary = entry.find("atom:summary", namespace).text.strip()
        link = entry.find("atom:id", namespace).text.strip()
        published = entry.find("atom:published", namespace).text.strip()

        papers.append({
            "title": title,
            "summary": summary,
            "link": link,
            "published": published,
        })

    return papers




if __name__ == "__main__":
    raw_papers = fetch_rag_papers(10)

    normalized_docs = [
        normalize_arxiv_paper(p) for p in raw_papers
    ]

    store = FaissVectorStore()
    store.add_documents(normalized_docs)

    query = "evaluation frameworks for LLM reasoning"

    results = store.semantic_search(query, top_k=3)

    print(f"\nSemantic search results for: '{query}'\n")

    for doc in results:
        print("=" * 80)
        print("Title:", doc.title)
        print("Published:", doc.published)
        print("URL:", doc.url)
