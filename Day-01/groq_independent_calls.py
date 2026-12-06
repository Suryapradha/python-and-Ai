import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

questions = [
    "What is Artificial Intelligence?",
    "What is Machine Learning?",
    "What is Deep Learning?"
]

for question in questions:
    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful AI teacher. Give simple answers."
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    print("\nQuestion:", question)
    print("AI Answer:", response.choices[0].message.content)
    print("-" * 50)