from app.processing.metadata import ResearchDocument


def build_embedding_text(doc: ResearchDocument) -> str:
    """
    Construct structured text for embedding.
    """

    structured_text = f"""
    Source: {doc.source}
    Title: {doc.title}
    Published: {doc.published}
    Summary:
    {doc.summary}
    """

    return structured_text.strip()
