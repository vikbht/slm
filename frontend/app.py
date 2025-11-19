import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.set_page_config(page_title="Offline SLM RAG", layout="wide")

st.title("Offline SLM Chat with RAG")

# Sidebar for ingestion
with st.sidebar:
    st.header("Document Ingestion")
    uploaded_files = st.file_uploader("Upload PDF or Text files", type=["pdf", "txt"], accept_multiple_files=True)
    
    if uploaded_files:
        if st.button("Ingest Documents"):
            with st.spinner("Ingesting..."):
                files = [('files', (file.name, file, file.type)) for file in uploaded_files]
                try:
                    response = requests.post(f"{API_URL}/ingest", files=files)
                    if response.status_code == 200:
                        data = response.json()
                        st.success(f"Ingested {len(data['filenames'])} files with {data['chunks_added']} total chunks!")
                    else:
                        st.error(f"Error: {response.text}")
                except Exception as e:
                    st.error(f"Connection error: {e}")

# Chat Interface
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask a question about your documents"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = requests.post(f"{API_URL}/chat", json={"message": prompt})
                if response.status_code == 200:
                    data = response.json()
                    answer = data["response"]
                    st.markdown(answer)
                    st.session_state.messages.append({"role": "assistant", "content": answer})
                    
                    with st.expander("View Context"):
                        for i, doc in enumerate(data["context"]):
                            st.markdown(f"**Chunk {i+1}:**\n{doc}")
                else:
                    st.error(f"Error: {response.text}")
            except Exception as e:
                st.error(f"Connection error: {e}")
