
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
    print("\n" + "=" * 65)
    print("QUESTION:", question)
    print("EXPANDED:", expand_query(question))

    keyword_results = retrieve_chunks(
        expand_query(question), chunks, top_k=5
    )
    semantic_results = retrieve_semantic(
        question, chunks, top_k=5
    )

    print("\nKEYWORD RESULTS:")
    for item in keyword_results:
        print(item["section"], "|", item["title"])

    print("\nSEMANTIC RESULTS:")
    for item in semantic_results:
        print(item["section"], "|", item["title"])
