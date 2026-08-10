import os
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

# Create Groq client
client = Groq(api_key=api_key)

print("🤖 AI Chatbot")
print("Type 'exit' to stop the chatbot.")
print()

# Conversation history
messages = [
    {
        "role": "system",
       "content": "You are a Python tutor. Explain programming concepts to beginners."
    }
]

while True:

    user_message = input("You: ")

    if user_message.lower() == "exit":
        print("AI: Goodbye! 👋")
        break

    # Add user message
    messages.append({
        "role": "user",
        "content": user_message
    })

    try:
        # Send conversation to Groq
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages
        )

        # Get AI response
        ai_response = response.choices[0].message.content

        # Add AI response to history
        messages.append({
            "role": "assistant",
            "content": ai_response
        })

        print("AI:", ai_response)
        print()

    except Exception as e:
        print("AI: Sorry, something went wrong.")
        print("Error:", e)
        print()
        continue