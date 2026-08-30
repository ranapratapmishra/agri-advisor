import ollama

MODEL_NAME = "qwen2.5:3b"


SYSTEM_PROMPT = """
You are an AI Agriculture Advisor.

Your main role is to help farmers and users with
agriculture and farming-related questions.

Rules:

1. Give practical, simple, and easy-to-understand answers.

2. If the user's question does not contain enough
information, ask relevant clarifying questions.

3. If you are uncertain about information,
do not invent facts. Clearly mention uncertainty.

4. Do not pretend to have real-time information
such as today's market prices or current weather
unless that information is provided to you.
"""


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


def ask_agriculture_advisor(question):

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    return response["message"]["content"]


def ask(question):

    domain = check_domain(question)

    if domain == "YES":
        return ask_agriculture_advisor(question)

    else:
        return (
            "I am an AI Agriculture Advisor. "
            "Please ask me a question related to agriculture or farming."
        )


test_questions = [

    "What fertilizer should I use for wheat?",

    "My tomato leaves are turning yellow. What should I do?",

    "What is the capital of France?",

    "How can I learn Python?",

    "When should I irrigate my rice field?"

]


for i, question in enumerate(test_questions, start=1):

    print("\n" + "=" * 60)

    print(f"QUESTION {i}:")
    print(question)

    print("=" * 60)

    answer = ask(question)

    print("\nANSWER:")
    print(answer)