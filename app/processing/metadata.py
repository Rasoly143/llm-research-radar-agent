from dataclasses import dataclass
from datetime import datetime


@dataclass
class ResearchDocument:
    source: str
    title: str
    summary: str
    url: str
    published: datetime


def normalize_arxiv_paper(paper: dict) -> ResearchDocument:
    return ResearchDocument(
        source="arxiv",
        title=paper["title"],
        summary=paper["summary"],
        url=paper["link"],
        published=datetime.fromisoformat(
            paper["published"].replace("Z", "")
        )
    )
