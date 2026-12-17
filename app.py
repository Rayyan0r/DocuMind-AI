import streamlit as st
import requests

# Configuration
st.set_page_config(
    page_title="DocuMind AI",
    page_icon="📚",
    layout="wide"
)

API_URL = "https://documind-ai-zc06.onrender.com"


# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "document_id" not in st.session_state:
    st.session_state.document_id = None

if "document_name" not in st.session_state:
    st.session_state.document_name = None


# Sidebar
with st.sidebar:

    st.title("📚 DocuMind AI")

    st.write("Your personal AI PDF assistant.")

    st.divider()

    st.subheader("Upload Document")

    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=["pdf"]
    )

    if st.button("Upload Document", use_container_width=True):

        if uploaded_file is None:

            st.warning("Please select a PDF first.")

        else:

            files = {
                "file": (
                    uploaded_file.name,
                    uploaded_file.getvalue(),
                    "application/pdf"
                )
            }

            try:

                with st.spinner("Processing your document..."):

                    response = requests.post(
                        f"{API_URL}/chat/documents/upload",
                        files=files,
                        timeout=300
                    )

                if response.status_code == 200:

                    result = response.json()

                    st.session_state.document_id = result["document_id"]

                    st.session_state.document_name = result["filename"]

                    st.session_state.messages = []

                    st.success("Document uploaded successfully!")

                    st.write(f"Pages: {result['total_pages']}")

                    st.write(f"Chunks: {result['total_chunks']}")

                else:

                    st.error(
                        response.json().get(
                            "detail",
                            "Upload failed."
                        )
                    )

            except requests.exceptions.RequestException:

                st.error("Could not connect to the backend.")


    st.divider()

    # Current document
    st.subheader("Current Document")

    if st.session_state.document_id:

        st.success(st.session_state.document_name)

    else:

        st.info("No document uploaded yet.")


    # Clear chat
    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = []

        st.rerun()


# Main chatbot interface
st.title("📚 DocuMind AI")

st.caption("Chat with your PDF documents using Artificial Intelligence.")

st.divider()


# Display chat history
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.write(message["content"])

        # Display source citations
        if message["role"] == "assistant" and message.get("sources"):

            st.caption("📚 Sources")

            for source in message["sources"]:

                st.write(
                    f"📄 {source['filename']} — Page {source['page_number']}"
                )


# Chat input
question = st.chat_input(
    "Ask something about your document...",
    disabled=not st.session_state.document_id
)


# Process question
if question:

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):

        st.write(question)


    # Generate AI answer
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            answer = ""
            sources = []

            try:

                response = requests.post(
                    f"{API_URL}/chat/ask",
                    json={
                        "question": question,
                        "document_id": st.session_state.document_id
                    },
                    timeout=120
                )

                if response.status_code == 200:

                    answer_data = response.json()

                    answer = answer_data["answer"]

                    sources = answer_data.get("sources", [])

                else:

                    answer = response.json().get(
                        "detail",
                        "Something went wrong."
                    )

            except requests.exceptions.RequestException:

                answer = "Could not connect to the backend."


            # Display answer
            st.write(answer)


            # Display sources
            if sources:

                st.caption("📚 Sources")

                for source in sources:

                    st.write(
                        f"📄 {source['filename']} — Page {source['page_number']}"
                    )


    # Save assistant response and sources
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": sources
    })

    st.rerun()