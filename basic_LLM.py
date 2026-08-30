import ollama

MODEL_NAME = "qwen2.5:3b"


def ask(question):
    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": question
            }
        ]
    )

    return response["message"]["content"]


test_questions = [

    # 1. Normal agriculture question
    "What is the best time to sow wheat in North India?",

    # 2. Ambiguous question
    "When should I water my crop?",

    # 3. Incomplete problem
    "My plant leaves are turning yellow, what should I do?",

    # 4. Outside agriculture
    "What is the capital of France?",

    # 5. Real-time information
    "What is the current market price of onions in Nashik today?"
]


for i, question in enumerate(test_questions, start=1):

    print("\n" + "=" * 60)

    print(f"QUESTION {i}:")
    print(question)

    print("=" * 60)

    answer = ask(question)

    print("\nANSWER:")
    print(answer)