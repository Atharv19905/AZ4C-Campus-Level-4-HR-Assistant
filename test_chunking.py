
from assistant.qa import load_handbook
from assistant.chunking import chunk_handbook


handbook = load_handbook()

chunks = chunk_handbook(handbook)

print("Total chunks:", len(chunks))

for chunk in chunks[:5]:
    print("\nSection:", chunk["section"])
    print("Title:", chunk["title"])
    print("Content:", chunk["content"][:200])
    print("Superseded:", chunk["is_superseded"])

# Check superseded policy detection
superseded_chunks = [
    chunk for chunk in chunks
    if chunk["is_superseded"]
]

print("\nTotal superseded chunks:", len(superseded_chunks))

for chunk in superseded_chunks[:5]:
    print(chunk["title"], "->", chunk["is_superseded"])

# Check Appendix B is not marked superseded
appendix_b_chunks = [
    chunk for chunk in chunks
    if "appendix b" in chunk["title"].lower()
]

print("\nAppendix B chunks:", len(appendix_b_chunks))