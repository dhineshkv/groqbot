import streamlit as st
import requests
import os
import time
from dotenv import load_dotenv

# Load API Key
load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")

API_URL = "https://api.groq.com/openai/v1/chat/completions"

st.set_page_config(page_title="GroqBot", page_icon="🤖")

# ✅ Inject Custom CSS for Better UI
st.markdown("""
<style>
.chat-bubble-user {
    background-color: #1E88E5;
    color: white;
    padding: 12px;
    border-radius: 15px;
    width: fit-content;
    margin: 8px 0;
}
.chat-bubble-bot {
    background-color: #43A047;
    color: white;
    padding: 12px;
    border-radius: 15px;
    width: fit-content;
    margin: 8px 0;
}
</style>
""", unsafe_allow_html=True)

st.title("🤖 GroqBot — Upgraded ChatGPT-Style UI")

# ✅ System Personality
SYSTEM_PROMPT = """
You are GroqBot — a friendly, fast, funny, intelligent AI.
You reply clearly, helpfully, and with a modern tone.
Your personality = smart + supportive + slightly humorous.
"""

if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        ("system", SYSTEM_PROMPT)
    ]

# ✅ Display Chat History
for role, content in st.session_state.chat_history:
    if role == "user":
        st.markdown(f"<div class='chat-bubble-user'>👤 {content}</div>", unsafe_allow_html=True)
    elif role == "assistant":
        st.markdown(f"<div class='chat-bubble-bot'>🤖 {content}</div>", unsafe_allow_html=True)

# ✅ User Input
user_input = st.chat_input("Type your message...")

if user_input:
    # Store user message
    st.session_state.chat_history.append(("user", user_input))
    st.markdown(f"<div class='chat-bubble-user'>👤 {user_input}</div>", unsafe_allow_html=True)

    # Prepare messages for Groq
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for role, content in st.session_state.chat_history:
        if role in ["user", "assistant"]:
            messages.append({"role": role, "content": content})

    payload = {
        "model": "llama-3.1-8b-instant",
        "messages": messages
    }

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = requests.post(API_URL, headers=headers, json=payload)

        if response.status_code == 200:
            bot_reply = response.json()["choices"][0]["message"]["content"]

            # ✅ Typing Animation
            animated_text = ""
            placeholder = st.empty()

            for char in bot_reply:
                animated_text += char
                placeholder.markdown(
                    f"<div class='chat-bubble-bot'>🤖 {animated_text}</div>",
                    unsafe_allow_html=True
                )
                time.sleep(0.01)

            st.session_state.chat_history.append(("assistant", bot_reply))

        else:
            st.error(f"Error {response.status_code}: {response.text}")
