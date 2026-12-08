
"""Hybrid retrieval combining keyword and semantic search."""

from assistant.retrieval import retrieve_chunks
from assistant.semantic import retrieve_semantic


def expand_query(question: str) -> str:
    """Add common policy-related synonyms."""
    expanded = question
    lower_question = question.lower()

    if "vacation" in lower_question:
        expanded += " earned leave annual leave entitlement days"

    if "serve" in lower_question and (
        "leav" in lower_question or "company" in lower_question
    ):
        expanded += " notice period resignation"

    return expanded


def retrieve_hybrid(
    question: str, chunks: list[dict], top_k: int = 5
) -> list[dict]:

    expanded_question = expand_query(question)

    keyword_results = retrieve_chunks(
        expanded_question, chunks, top_k=10
    )

    semantic_results = retrieve_semantic(
        question, chunks, top_k=10
    )

    keyword_ranks = {
        (c["section"], c["title"]): rank
        for rank, c in enumerate(keyword_results, start=1)
    }

    semantic_ranks = {
        (c["section"], c["title"]): rank
        for rank, c in enumerate(semantic_results, start=1)
    }

    chunk_lookup = {}

    for chunk in keyword_results + semantic_results:
        key = (chunk["section"], chunk["title"])
        chunk_lookup[key] = chunk

    all_keys = set(keyword_ranks) | set(semantic_ranks)

    ranked_keys = sorted(
        all_keys,
        key=lambda key: (
            keyword_ranks.get(key, float("inf")),
            semantic_ranks.get(key, float("inf")),
            key[0] is None
        )
    )

    return [
        chunk_lookup[key]
        for key in ranked_keys[:top_k]
    ]
