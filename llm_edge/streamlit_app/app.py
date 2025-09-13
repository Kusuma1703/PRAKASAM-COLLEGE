import streamlit as st
import requests
import json
import uuid

# Page setup
st.set_page_config(page_title="Offline LLM Chat", layout="wide")

if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

if 'session_id' not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

st.title("💬 Offline Chatbot using Local LLM")

st.sidebar.markdown("**Session ID**: " + st.session_state.session_id[:8])
if st.sidebar.button("New Chat"):
    st.session_state.chat_history = []
    st.session_state.session_id = str(uuid.uuid4())
    st.experimental_rerun()

# Show chat history
for chat in st.session_state.chat_history:
    st.markdown(f"**You:** {chat['query']}")
    st.markdown(f"**Assistant:** {chat['answer']}")

# User input
query = st.text_input("Ask me anything:")

if st.button("Send") and query:
    with st.spinner("Thinking..."):
        try:
            response = requests.post(
                "http://localhost:5001/query",
                headers={"Content-Type": "application/json"},
                data=json.dumps({
                    "query": query,
                    "session_id": st.session_state.session_id
                })
            )
            if response.status_code == 200:
                answer = response.json().get('answer', '')
                st.session_state.chat_history.append({"query": query, "answer": answer})
                st.rerun()
            else:
                st.error("Backend error")
        except Exception as e:
            st.error(f"Connection error: {e}")
