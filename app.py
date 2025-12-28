import streamlit as st
from chat import init_chat, get_bot_reply
from styles import STYLE

st.set_page_config(
    page_title="🌱 Alex — Renewable Energy Assistant",
    page_icon="🌞",
    layout="wide"
)

st.markdown(STYLE, unsafe_allow_html=True)

st.title("🌱 Alex — Renewable Energy Chatbot")
st.write("Ask anything about renewable energy. Other topics are restricted.")

st.sidebar.header("About Alex")
st.sidebar.write("""
Alex is an AI-powered renewable-energy assistant.
I can help you understand:
- Solar power
- Wind energy
- Hydropower
- Biomass
- Climate & sustainability
""")

# ---------------------------------------------------------
# Initialize chat state
# ---------------------------------------------------------
init_chat()

# ---------------------------------------------------------
# Input box (MUST be before button)
# ---------------------------------------------------------
user_input = st.text_input("Ask Alex:", key="input_box")

# ---------------------------------------------------------
# Process when Send button is clicked
# ---------------------------------------------------------
if st.button("Send"):
    if user_input.strip() != "":
        reply = get_bot_reply(user_input)
        st.session_state.messages.append({
            "role": "assistant",
            "content": reply
        })
        st.rerun()

# ---------------------------------------------------------
# Display chat messages AFTER handling input
# ---------------------------------------------------------
for msg in st.session_state.messages:
    if msg["role"] == "system":
        continue

    css = "user-msg" if msg["role"] == "user" else "bot-msg"

    st.markdown(
        f"<div class='chat-box {css}'><b>{msg['role'].capitalize()}:</b> {msg['content']}</div>",
        unsafe_allow_html=True
    )
