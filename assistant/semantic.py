
"""Semantic retrieval using Sentence Transformers."""

from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


model = SentenceTransformer("all-MiniLM-L6-v2")


def retrieve_semantic(
    question: str,
    chunks: list[dict],
    top_k: int = 5
) -> list[dict]:

    current_chunks = [
        chunk for chunk in chunks
        if not chunk["is_superseded"]
    ]

    if not current_chunks:
        return []

    # Embed titles and content separately.
    titles = [chunk["title"] for chunk in current_chunks]

    contents = [
        chunk["content"] for chunk in current_chunks
    ]

    question_embedding = model.encode([question])
    title_embeddings = model.encode(titles)
    content_embeddings = model.encode(contents)

    title_scores = cosine_similarity(
        question_embedding, title_embeddings
    )[0]

    content_scores = cosine_similarity(
        question_embedding, content_embeddings
    )[0]

    # Give policy headings more importance.
    combined_scores = (
        0.65 * title_scores +
        0.35 * content_scores
    )

    ranked_indices = combined_scores.argsort()[::-1][:top_k]

    return [
        current_chunks[index]
        for index in ranked_indices
    ]
