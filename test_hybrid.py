
from assistant.qa import load_handbook
from assistant.chunking import chunk_handbook
from assistant.hybrid import retrieve_hybrid


handbook = load_handbook()
chunks = chunk_handbook(handbook)

questions = [
    "How many days of earned leave do I get?",
    "What is my annual vacation entitlement?",
    "What is the notice period?",
    "How long must I serve before leaving the company?",
    "How many days can I work from home?",
    "How many days am I allowed to work remotely?",
    "What is the hotel allowance for business travel?",
    "What is the maximum hotel reimbursement per night?"
]

for question in questions:

    print("\nQuestion:", question)

    results = retrieve_hybrid(question, chunks)

    for result in results[:3]:
        print(
            "Section:", result["section"],
            "| Title:", result["title"]
        )
