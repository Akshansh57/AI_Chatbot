import streamlit as st
from logic import process_message, get_greeting

st.set_page_config(
    page_title="TalentScout - AI Hiring Assistant",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 TalentScout - AI Hiring Assistant")
st.write("Welcome! I will help collect your details and generate relevant technical questions.")

if "messages" not in st.session_state:
    st.session_state["messages"] = []

# Send greeting automatically once
if not st.session_state["messages"]:
    greeting = get_greeting()
    st.session_state["messages"].append({"role": "assistant", "content": greeting})

# Display previous messages
for msg in st.session_state["messages"]:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# User input
user_input = st.chat_input("Type your message here...")

if user_input:
    st.session_state["messages"].append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    # Process response
    response = process_message(user_input)

    st.session_state["messages"].append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.write(response)
