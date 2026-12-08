
"""Retrieve relevant handbook sections using keyword matching."""

import re
from collections import Counter


def tokenize(text: str) -> list[str]:
    """Convert text into lowercase words."""
    return re.findall(r"\b[a-zA-Z0-9]+\b", text.lower())



import math
from collections import Counter


def retrieve_chunks(
    question: str,
    chunks: list[dict],
    top_k: int = 5
) -> list[dict]:

    stop_words = {
        "the", "is", "a", "an", "of", "to", "for", "do",
        "i", "my", "me", "what", "how", "many", "can",
        "does", "and", "in", "on", "are", "am", "get",
        "you", "your", "it", "this", "that"
    }

    question_words = set(tokenize(question)) - stop_words

    # Only current handbook sections are eligible for retrieval.
    current_chunks = [
        chunk for chunk in chunks
        if not chunk["is_superseded"]
    ]

    if not question_words or not current_chunks:
        return []

    # Count how many chunks contain each word.
    document_frequency = Counter()

    for chunk in current_chunks:
        words = set(tokenize(chunk["title"] + " " + chunk["content"]))
        document_frequency.update(words)

    total_documents = len(current_chunks)
    scored_chunks = []

    for chunk in current_chunks:

        title_words = tokenize(chunk["title"])
        content_words = tokenize(chunk["content"])

        title_counts = Counter(title_words)
        content_counts = Counter(content_words)

        score = 0.0

        for word in question_words:

            # Words appearing in fewer sections receive more weight.
            df = document_frequency[word]
            idf = math.log(
                (total_documents + 1) / (df + 1)
            ) + 1

            title_tf = min(title_counts[word], 3)
            content_tf = min(content_counts[word], 3)

            # A heading match is more important than a body match.
            score += idf * (
                (2.0 * title_tf) + content_tf
            )

        if score > 0:
            scored_chunks.append((score, chunk))

    scored_chunks.sort(
        key=lambda item: item[0],
        reverse=True
    )

    return [
        chunk for score, chunk in scored_chunks[:top_k]
    ]

