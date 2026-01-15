import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="PDF RAG Chatbot", layout="wide")

# --------------------------------------------------
# SIDEBAR: PDF UPLOAD
# --------------------------------------------------
with st.sidebar:
    st.title("📂 Knowledge Update")
    st.write("Upload an additional PDF to extend the chatbot's knowledge.")

    uploaded_file = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

    if uploaded_file and st.button("Upload PDF"):
        with st.spinner("Uploading and processing PDF..."):
            files = {"file": uploaded_file}
            response = requests.post(f"{API_URL}/upload", files=files)

        if response.status_code == 200:
            st.success("✅ PDF uploaded and merged with base knowledge")
        else:
            st.error("❌ Failed to upload PDF")


# --------------------------------------------------
# MAIN CHAT UI
# --------------------------------------------------
st.title("💬 PDF RAG Chatbot")
st.caption("Ask questions directly. Base PDF is already loaded.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Render chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_input = st.chat_input("Ask a question about the PDF...")

if user_input:
    # Show user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # Call backend
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = requests.post(
                f"{API_URL}/ask",
                params={"question": user_input}
            )

            if response.status_code == 200:
                answer = response.json()["answer"]
            else:
                answer = "❌ Error getting response from server."

            st.markdown(answer)

    # Save assistant response
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )
