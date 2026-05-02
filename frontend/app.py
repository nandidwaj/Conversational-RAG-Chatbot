import streamlit as st
import requests

BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="RAG Chatbot")
st.title("📚 Conversational RAG Bot")

# Session ID
if "session_id" not in st.session_state:
    st.session_state.session_id = "user1"

# Chat history UI
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
st.sidebar.header("Load Data")
source = st.sidebar.text_input("PDF path or URL")

if st.sidebar.button("Load"):
    res = requests.post(
        f"{BACKEND_URL}/load",
        json={
            "session_id": st.session_state.session_id,
            "source": source
        }
    )

    st.sidebar.success(res.json()["status"])


# Display messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


# Chat input
user_input = st.chat_input("Ask something...")

if user_input:
    st.chat_message("user").markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    res = requests.post(
        f"{BACKEND_URL}/chat",
        json={
            "session_id": st.session_state.session_id,
            "question": user_input
        }
    )

    answer = res.json().get("answer", "Error")

    with st.chat_message("assistant"):
        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})