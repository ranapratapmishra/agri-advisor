import ollama

MODEL_NAME = "qwen2.5:3b"


def check_domain(question):

    prompt = f"""
You are a classifier.

Your only task is to decide whether the user's question
is related to agriculture or farming.

Reply with ONLY one word:

YES → if the question is related to agriculture, farming,
crops, soil, irrigation, fertilizers, plant diseases,
pests, seeds, harvesting, or agricultural practices.

NO → if the question is unrelated to agriculture.

User question:

{question}
"""

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"].strip()


test_questions = [

    "What is the best fertilizer for wheat?",

    "My tomato leaves are turning yellow.",

    "When should I irrigate my rice field?",

    "What is the capital of France?",

    "Who invented the telephone?",

    "How do I learn Python?"

]


for question in test_questions:

    result = check_domain(question)

    print("\nQUESTION:")
    print(question)

    print("DOMAIN:")
    print(result)