import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

# Create Groq client
client = Groq(api_key=api_key)

# Page configuration
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖"
)

# Title
st.title("🤖 AI Chatbot")
st.write("Ask me anything!")

if st.sidebar.button("🧹 Clear Chat"):
    st.session_state.messages = [
        {
            "role": "system",
            "content": "You are a helpful AI assistant. Explain things clearly and simply."
        }
    ]
    st.rerun()

# Store conversation history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": "You are a helpful AI assistant. Explain things clearly and simply."
        }
    ]

# Display previous messages
for message in st.session_state.messages:

    if message["role"] != "system":

        with st.chat_message(message["role"]):
            st.write(message["content"])

# Get user input
user_message = st.chat_input("Type your message...")

if user_message:

    # Add user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_message
    })

    # Display user message
    with st.chat_message("user"):
        st.write(user_message)

    try:

        # Send conversation to Groq
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=st.session_state.messages
        )

        # Get AI response
        ai_response = response.choices[0].message.content

        # Add AI response to history
        st.session_state.messages.append({
            "role": "assistant",
            "content": ai_response
        })

        # Display AI response
        with st.chat_message("assistant"):
            st.write(ai_response)

    except Exception as e:

        st.error("Sorry, something went wrong.")
        st.error(str(e))