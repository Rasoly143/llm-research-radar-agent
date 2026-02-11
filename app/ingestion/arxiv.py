import requests
import xml.etree.ElementTree as ET
from app.processing.metadata import normalize_arxiv_paper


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
    raw_papers = fetch_rag_papers(3)

    normalized_docs = [
        normalize_arxiv_paper(p) for p in raw_papers
    ]

    for doc in normalized_docs:
        print("=" * 80)
        print("Source:", doc.source)
        print("Title:", doc.title)
        print("Published:", doc.published)
        print("URL:", doc.url)
        print("Summary:", doc.summary[:300], "...")

