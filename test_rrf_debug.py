
from assistant.qa import load_handbook
from assistant.chunking import chunk_handbook
from assistant.retrieval import retrieve_chunks
from assistant.semantic import retrieve_semantic
from assistant.hybrid import expand_query

handbook = load_handbook()
chunks = chunk_handbook(handbook)

questions = [
    "What is my annual vacation entitlement?",
    "How long must I serve before leaving the company?"
]

for question in questions:
    expanded = expand_query(question)

    keyword = retrieve_chunks(expanded, chunks, top_k=10)
    semantic = retrieve_semantic(question, chunks, top_k=10)

    keyword_ranks = {
        (c["section"], c["title"]): rank
        for rank, c in enumerate(keyword, start=1)
    }

    semantic_ranks = {
        (c["section"], c["title"]): rank
        for rank, c in enumerate(semantic, start=1)
    }

    all_keys = set(keyword_ranks) | set(semantic_ranks)

    print("\nQUESTION:", question)
    print("-" * 75)
    print("KEYWORD RANK | SEMANTIC RANK | SECTION | TITLE")

    scores = []

    for key in all_keys:
        kr = keyword_ranks.get(key)
        sr = semantic_ranks.get(key)

        score = (
            (1 / (60 + kr) if kr else 0)
            + (1 / (60 + sr) if sr else 0)
        )

        scores.append((score, key, kr, sr))

    for score, key, kr, sr in sorted(
        scores,
        key=lambda item: item[0],
        reverse=True
    ):
        print(
            kr, "|", sr, "|", key[0], "|", key[1],
            "| RRF:", round(score, 5)
        )
