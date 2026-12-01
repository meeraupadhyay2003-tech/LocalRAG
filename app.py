
import time
import streamlit as st

from ingestion.pipeline import ingest_pdf
from generation.rag_chain import generate_answer
from monitoring.logger import initialize_logs, log_query, get_logs
from retrieval.vector_store import list_documents


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="LocalRAG",
    page_icon="📚",
    layout="wide"
)

initialize_logs()


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

st.sidebar.title("📚 LocalRAG")

st.sidebar.write("Upload your PDFs and chat with your documents.")

uploaded_files = st.sidebar.file_uploader(
    "Upload PDF documents",
    type=["pdf"],
    accept_multiple_files=True
)

if st.sidebar.button("Process Documents", use_container_width=True):

    if not uploaded_files:
        st.sidebar.warning("Please upload at least one PDF.")

    else:
        for uploaded_file in uploaded_files:

            try:
                with st.sidebar.spinner(
                    f"Processing {uploaded_file.name}..."
                ):
                    chunk_count = ingest_pdf(uploaded_file)

                st.sidebar.success(
                    f"{uploaded_file.name}: {chunk_count} chunks stored."
                )

            except Exception as error:
                st.sidebar.error(
                    f"Could not process {uploaded_file.name}: {error}"
                )


# --------------------------------------------------
# STORED DOCUMENTS
# --------------------------------------------------

st.sidebar.divider()
st.sidebar.subheader("📂 Stored Documents")

try:
    documents = list_documents()

    if documents:
        for document in documents:
            st.sidebar.write(f"📄 {document}")
    else:
        st.sidebar.info("No documents stored yet.")

except Exception as error:
    st.sidebar.error(f"Could not load documents: {error}")


# --------------------------------------------------
# QUERY LOGS
# --------------------------------------------------

st.sidebar.divider()

if st.sidebar.button("View Query Logs", use_container_width=True):

    st.subheader("📊 Query History")

    try:
        logs = get_logs()

        if logs:
            for log in logs:
                timestamp, question, answer, sources, response_time = log

                with st.expander(f"❓ {question}"):

                    st.write(f"**Timestamp:** {timestamp}")

                    st.write("**Answer:**")
                    st.write(answer)

                    st.write("**Sources:**")
                    st.write(sources)

                    st.write(
                        f"**Response time:** {response_time:.2f} seconds"
                    )

        else:
            st.info("No queries have been recorded yet.")

    except Exception as error:
        st.error(f"Could not load query logs: {error}")


# --------------------------------------------------
# MAIN CHAT INTERFACE
# --------------------------------------------------

st.title("📚 LocalRAG")
st.caption(
    "A local Retrieval-Augmented Generation (RAG) system "
    "for chatting with your PDF documents."
)

st.divider()


# Display previous conversation messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message["role"] == "assistant" and message.get("sources"):

            with st.expander("📖 View Sources"):

                for source in message["sources"]:
                    st.write(
                        f"📄 **{source['source']}** — "
                        f"Page {source['page']}"
                    )


# --------------------------------------------------
# CHAT INPUT AND ANSWER GENERATION
# --------------------------------------------------

question = st.chat_input("Ask something about your documents...")

if question:

    # Display and save user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Generate answer
    with st.chat_message("assistant"):

        try:
            with st.spinner("Searching documents and generating answer..."):

                start_time = time.time()

                result = generate_answer(question)

                response_time = time.time() - start_time

                answer = result["answer"]
                sources = result.get("sources", [])

            st.markdown(answer)

            # Display source references
            if sources:

                with st.expander("📖 View Sources"):

                    for source in sources:
                        st.write(
                            f"📄 **{source['source']}** — "
                            f"Page {source['page']}"
                        )

            # Save assistant response
            st.session_state.messages.append({
                "role": "assistant",
                "content": answer,
                "sources": sources
            })

            # Store query in SQLite database
            log_query(
                question,
                answer,
                sources,
                response_time
            )

            st.caption(
                f"Response generated in {response_time:.2f} seconds"
            )

        except Exception as error:

            error_message = f"Something went wrong: {error}"

            st.error(error_message)

            st.session_state.messages.append({
                "role": "assistant",
                "content": error_message,
                "sources": []
            })


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "LocalRAG | Powered by Streamlit, Ollama and ChromaDB"
)
