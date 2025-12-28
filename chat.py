import streamlit as st
from groq_client import get_groq_response
from utils import is_renewable_related

SYSTEM_MESSAGE = """
You are Alex — a renewable-energy expert bot.
You ONLY answer renewable-energy related topics.
If the user asks something unrelated, say:
"Sorry, I can only answer renewable-energy related questions."
"""

def init_chat():
    if "messages" not in st.session_state:
        st.session_state.messages = [{"role": "system", "content": SYSTEM_MESSAGE}]

def add_user_message(msg):
    st.session_state.messages.append({"role": "user", "content": msg})

def get_bot_reply(user_msg):
    if not is_renewable_related(user_msg):
        st.session_state.messages.append({"role": "user", "content": user_msg})
        return "Sorry, I can only answer renewable-energy related questions."

    # Add user msg
    st.session_state.messages.append({"role": "user", "content": user_msg})

    # Get Groq response
    reply = get_groq_response(st.session_state.messages)

    return reply


