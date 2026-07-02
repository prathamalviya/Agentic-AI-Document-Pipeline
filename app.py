import streamlit as st
from agents.ingestion_agent import IngestionAgent
from agents.extraction_agent import ExtractionAgent
from agents.supervisor_agent import SupervisorAgent
from utils.text_chunker import TextChunker
from vector_db.chroma_store import store_chunks

# Page Configuration
st.set_page_config(
    page_title="Agentic AI Document Processing Pipeline",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Agentic AI Document Processing Pipeline")
st.markdown("---")

# Initialize Agents
ingestion_agent = IngestionAgent()
extraction_agent = ExtractionAgent()
chunker = TextChunker()
supervisor = SupervisorAgent()

# File Upload
uploaded_file = st.file_uploader(
    "Upload your document",
    type=[
        "pdf",
        "docx",
        "txt",
        "csv",
        "xlsx",
        "xls",
        "pptx",
        "ppt",
        "png",
        "jpg",
        "jpeg"
    ]
)

# Process Uploaded File
if uploaded_file:

    st.info("Saving document...")
    file_path = ingestion_agent.save_file(uploaded_file)
    st.success("Document uploaded successfully.")

    st.info("Extracting text...")
    extracted_text = extraction_agent.extract_text(file_path)

    if extracted_text.strip() == "":
        st.error("No text could be extracted.")
        st.stop()

    st.success("Text extraction completed.")
    st.info("Splitting document into chunks...")
    chunks = chunker.split(extracted_text)
    st.success(f"{len(chunks)} chunks created.")
    st.info("Generating embeddings and storing in ChromaDB...")
    store_chunks(chunks)
    st.success("Document indexed successfully.")
    st.markdown("---")
    st.subheader("Document Preview")

    st.text_area(
        "Extracted Text",
        extracted_text[:3000],
        height=300
    )

    st.markdown("---")
    st.subheader("Ask Questions")
    user_question = st.text_input(
        "Enter your question"
    )

    if st.button("Submit Question"):
        if user_question.strip() == "":
            st.warning("Please enter a question.")

        else:
            with st.spinner("AI is thinking..."):
                result = supervisor.execute(user_question)
            st.markdown("## Answer")
            st.write(result["answer"])