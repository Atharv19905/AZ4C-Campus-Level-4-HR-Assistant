
from assistant.qa import load_handbook
from assistant.chunking import chunk_handbook
from assistant.retrieval import retrieve_chunks


handbook = load_handbook()
chunks = chunk_handbook(handbook)

questions = [
    "How many days of earned leave do I get?",
    "What is the notice period?",
    "How many days can I work from home?",
    "What is the hotel allowance for business travel?"
]

for question in questions:

    print("\nQuestion:", question)

    results = retrieve_chunks(question, chunks)

    for result in results[:3]:
        print(
            "Section:", result["section"],
            "| Title:", result["title"]
        )


paraphrased_questions = [
    "What is my annual vacation entitlement?",
    "How long must I serve before leaving the company?",
    "How many days am I allowed to work remotely?",
    "What is the maximum hotel reimbursement per night?"
]

print("\n--- PARAPHRASED QUESTION TESTS ---")

for question in paraphrased_questions:

    print("\nQuestion:", question)

    results = retrieve_chunks(question, chunks)

    if not results:
        print("No matching sections found")
        continue

    for result in results[:3]:
        print(
            "Section:", result["section"],
            "| Title:", result["title"]
        )
