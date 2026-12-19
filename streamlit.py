
import streamlit as st
import io
from docx import Document
from pdf_extractor import extract_text_from_pdf
from jd_processor import process_job_description
from resume_processor import process_resume
from similarity import calculate_similarity
from ranking import rank_candidates

# ---------------------------------
# 1. Page Configuration
# ---------------------------------

st.set_page_config(
    page_title="TalentMatch AI",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ---------------------------------
# 2. Custom CSS
# ---------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #E4EEEA;
}

/* Main content spacing */
.block-container {
    padding-top: 1.5rem;
    padding-bottom: 1rem;
    max-width: 1400px;
}

/* Header */
.main-title {
    color: #245B50;
    font-size: 30px;
    font-weight: 800;
    margin-bottom: 0;
}

.subtitle {
    color: #687C74;
    font-size: 14px;
}

/* Input panels */
[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF;
    border: 1px solid #D8E5DE;
    border-radius: 14px;
    padding: 16px;
}

/* Equal-height input panels */
[data-testid="stHorizontalBlock"] 
> [data-testid="column"] 
[data-testid="stVerticalBlockBorderWrapper"] {
    min-height: 390px;
}

/* Text area */
.stTextArea textarea {
    background-color: #F2F6F3 !important;
    border: 1px solid #D8E5DE !important;
    border-radius: 9px !important;
    color: #245B50 !important;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background-color: #F2F6F3;
    border: 1px dashed #A9CDB8;
    border-radius: 10px;
    padding: 8px;
}

/* Buttons */
.stButton > button {
    background-color: #3E8E7E !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 2px solid #3E8E7E !important;
    border-radius: 10px !important;
    padding: 12px 25px !important;
    font-weight: 700 !important;
    font-size: 16px !important;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background-color: #2D7567 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border-color: #2D7567 !important;
}

/* Section headings */
h1, h2, h3 {
    color: #245B50 !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    padding: 14px;
    border-radius: 12px;
    border: 1px solid #D8E5DE;
}

[data-testid="stMetricLabel"] {
    color: #687C74 !important;
}

[data-testid="stMetricValue"] {
    color: #245B50 !important;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border-radius: 10px;
    overflow: hidden;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------
# 3. Header
# ---------------------------------



st.divider()

# ---------------------------------
# 4. Input Sections
# ---------------------------------

left_col, right_col = st.columns(2, gap="large")


# LEFT PANEL - Job Description

with left_col:

    with st.container(border=True):

        st.subheader("📋 Job Description")

        st.caption("Paste your job description or upload a document.")

        jd_text = st.text_area(
            "Paste your job description",
            placeholder="Paste job description here...",
            height=105,
            label_visibility="collapsed"
        )

        st.markdown(
            "<div style='text-align:center; color:#81918A;"
            "font-size:13px; margin:5px;'>OR</div>",
            unsafe_allow_html=True
        )

        jd_file = st.file_uploader(
            "Drop JD PDF/DOCX here",
            type=["pdf", "docx"],
            accept_multiple_files=False,
            key="jd_upload"
        )

        st.caption("Supported formats: PDF and DOCX")


# RIGHT PANEL - Candidate Resumes

with right_col:

    with st.container(border=True):

        st.subheader("📄 Candidate Resumes")

        st.caption("Upload multiple candidate resumes.")

        st.write("")
        st.write("")

        resume_files = st.file_uploader(
            "Drop PDF files here",
            type=["pdf"],
            accept_multiple_files=True,
            key="resume_upload"
        )

        st.write("")

        if resume_files:
            st.success(
                f"{len(resume_files)} resume(s) uploaded successfully."
            )
        else:
            st.caption("You can upload multiple PDF resumes.")


# ---------------------------------
# 5. Start Screening Button
# ---------------------------------

st.write("")

button_col1, button_col2, button_col3 = st.columns([1, 2, 1])

with button_col2:

    start_screening = st.button(
        "Start Screening →",
        use_container_width=True
    )


# ---------------------------------
# 6. Backend Processing
# ---------------------------------

if start_screening:

    if not jd_text.strip() and jd_file is None:

        st.error("Please provide a job description.")

    elif jd_text.strip() and jd_file is not None:

        st.warning(
            "Please use either pasted text or a JD file, not both."
        )

    elif not resume_files:

        st.error("Please upload at least one candidate resume.")

    else:

        try:

            with st.spinner("Screening candidates..."):

                # Extract Job Description

                if jd_text.strip():

                    job_description = jd_text

                elif jd_file.name.lower().endswith(".pdf"):

                    job_description = extract_text_from_pdf(
                        jd_file.getvalue()
                    )

                elif jd_file.name.lower().endswith(".docx"):

                    document = Document(
                        io.BytesIO(jd_file.getvalue())
                    )

                    job_description = "\n".join(
                        paragraph.text
                        for paragraph in document.paragraphs
                    )

                if not job_description.strip():
                    st.error(
                        "No readable text found in the job description."
                    )
                    st.stop()

                # Process Job Description

                jd_result = process_job_description(
                    job_description
                )

                # Process Candidate Resumes

                candidate_results = {}

                for resume in resume_files:

                    resume_text = extract_text_from_pdf(
                        resume.getvalue()
                    )

                    if not resume_text.strip():
                        continue

                    result = process_resume(resume_text)

                    candidate_results[resume.name] = result

                if not candidate_results:
                    st.error(
                        "No readable text found in the uploaded resumes."
                    )
                    st.stop()

                # Calculate Similarity

                similarity_scores = calculate_similarity(
                    jd_result["cleaned_text"],
                    candidate_results
                )

                # Rank Candidates

                ranked_candidates = rank_candidates(
                    similarity_scores
                )

            # ---------------------------------
            # 7. Screening Results
            # ---------------------------------

            st.success("Screening completed successfully!")

            st.markdown("---")

            st.subheader("📊 Screening Overview")

            total_resumes = len(resume_files)
            processed_resumes = len(candidate_results)
            top_score = ranked_candidates[0][1]

            metric1, metric2, metric3 = st.columns(3)

            metric1.metric(
                "Total Resumes",
                total_resumes
            )

            metric2.metric(
                "Processed",
                processed_resumes
            )

            metric3.metric(
                "Top Match",
                f"{top_score:.2f}%"
            )

            # ---------------------------------
            # 8. Candidate Rankings
            # ---------------------------------

            st.write("")

            st.subheader("🏆 Candidate Rankings")

            table_data = []

            for rank, (filename, score) in enumerate(
                ranked_candidates, start=1
            ):

                table_data.append({
                    "Rank": rank,
                    "Candidate": filename,
                    "Match Score": f"{score:.2f}%"
                })

            st.dataframe(
                table_data,
                use_container_width=True,
                hide_index=True,
                height=260
            )

            # ---------------------------------
            # 9. Candidate Skills
            # ---------------------------------

            with st.expander("View Candidate Skills"):

                for filename, result in candidate_results.items():

                    st.markdown(f"**{filename}**")

                    st.write(
                        "Extracted Skills:",
                        ", ".join(result["skills"])
                    )

                    st.divider()

        except Exception as e:

            st.error(f"An error occurred during screening: {e}")


# ---------------------------------
# 10. Footer
# ---------------------------------

st.markdown("""
<div style="
    text-align:center;
    color:#81918A;
    font-size:12px;
    padding:15px;">
    TalentMatch AI · Intelligent Recruitment Screening
</div>
""", unsafe_allow_html=True)
