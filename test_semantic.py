
from assistant.qa import load_handbook
from assistant.chunking import chunk_handbook
from assistant.semantic import retrieve_semantic


handbook = load_handbook()
chunks = chunk_handbook(handbook)

questions = [
    "What is my annual vacation entitlement?",
    "How long must I serve before leaving the company?",
    "How many days am I allowed to work remotely?",
    "What is the maximum hotel reimbursement per night?"
]

for question in questions:

    print("\nQuestion:", question)

    results = retrieve_semantic(question, chunks)

    for result in results[:3]:
        print(
            "Section:", result["section"],
            "| Title:", result["title"]
        )


from assistant.semantic import model

print("\n--- MODEL DIAGNOSTICS ---")

print("Model maximum sequence length:", model.max_seq_length)

print("\n--- CHUNK LENGTHS ---")

for chunk in chunks:
    token_count = len(model.tokenizer.encode(
        chunk["title"] + " " + chunk["content"],
        add_special_tokens=True
    ))

    if token_count > model.max_seq_length:
        print(
            "Long chunk:",
            chunk["section"],
            chunk["title"],
            "| Tokens:",
            token_count
        )
