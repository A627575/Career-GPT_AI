import streamlit as st

from resume_parser import extract_text

from career_recomender import recommend_career

from rag_engine import (
    create_vector_store,
    retrieve_context
)

st.set_page_config(
    page_title="AI Career Advisor",
    layout="wide"
)

st.title("AI Career Advisor")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf","docx"]
)

if uploaded_file:

    resume_text = extract_text(
        uploaded_file
    )

    recommendation = recommend_career(
        resume_text
    )

    st.subheader(
        "Recommended Career"
    )

    st.success(
        recommendation["job"]
    )

    st.subheader(
        "Required Skills"
    )

    st.write(
        recommendation["skills"]
    )

    st.subheader(
        "Suggested Certification"
    )

    st.info(
        recommendation["certification"]
    )

    db = create_vector_store(
        resume_text
    )

    st.subheader(
        "Ask Career Questions"
    )

    query = st.text_input(
        "Ask anything"
    )

    if st.button(
        "Get Advice"
    ):

        context = retrieve_context(
            query,
            db
        )

        st.write(
            context
        )