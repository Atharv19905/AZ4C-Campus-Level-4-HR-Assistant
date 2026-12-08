
from assistant.qa import answer

questions = [
    "How many days of earned leave do I get?",
    "What is the notice period?",
    "How many days can I work from home?",
    "What is the highest hotel limit per night across all grades, "
    "including the additional allowance for Mumbai, Delhi and Bengaluru?",
    "Do employees get free international holidays?",
]

for question in questions:
    print("\nQuestion:", question)

    result = answer(question)

    print("Answer:", result["answer"])
    print("Section:", result["section"])
