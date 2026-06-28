import streamlit as st 
st.title("Agentic AI Document Pipeline")
uploaded_file=st.file_uploader(
    "Upload Document"
)

query=st.text_input(
    "Ask Question"
)

from agents.ingestion_agent import IngestionAgent
from agents.extraction_agent import ExtractionAgent
if uploaded_file:
    ingestion=IngestionAgent()
    path=ingestion.save_file(
        uploaded_file
    )
    
    extractor=ExtractionAgent()
    text=extractor.extract_text(
        path
    )

    st.success(
        "Text Extracted"
    )
   
    st.text_area(
        "Preview",
        text[:3000],
        height=300
    )
