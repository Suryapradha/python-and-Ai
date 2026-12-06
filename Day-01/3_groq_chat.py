import os
from dotenv import load_dotenv
from groq import Groq

# Load API key from .env file
load_dotenv()

# Initialize Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Conversation history
messages = [
    {
        "role": "system",
        "content": "You are a helpful AI assistant."
    }
]

print("Welcome to Groq Chat!")
print("Type 'exit' to stop the conversation.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Chat ended. Goodbye!")
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages
    )

    assistant_reply = response.choices[0].message.content

    print("AI:", assistant_reply)

    messages.append({
        "role": "assistant",
        "content": assistant_reply
    })