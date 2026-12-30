import streamlit as st
from utils.text_extractor import exctract_pdf_text,exctract_docx_text
from utils.matcher import analyze_resume
from utils.text_preprocessor import clean_text
st.title("AI Resume & Job Description Matcher")
st.write("Upload your resume and compare it with a job description.")
uploaded_file=st.file_uploader(
    "upload your resume",
    type=["pdf","docx"]
)
job_description=st.text_area(
    "Paste Job Description here....",
    height=250
)
if st.button("Analyze Resume"):
    if uploaded_file is None:
        st.warning("Please upload your resume in pdf or docx format.")
    elif job_description.strip()=="":
        st.warning("please enter a job description.")
    else:
        if uploaded_file.name.endswith(".pdf"):
            resume_text=exctract_pdf_text(uploaded_file)
        else:
            resume_text=exctract_docx_text(uploaded_file)
        resume_text=clean_text(resume_text)
        job_description=clean_text(job_description)
        result=analyze_resume(resume_text,job_description)
        st.subheader("Resume Analysis Results")
        st.metric(
            "Similarity Score",
            f"{result['similarity_score']}%"
        )
        st.subheader("Matched Skills")
        if result["matched_skills"]:
            st.write(result["matched_skills"])
        else:
            st.info("No Matched skills found.")
        st.subheader("Missing Skills")
        if result["missing_skills"]:
            st.write(result["missing_skills"])
        else:
            st.success("No Missing skills detected")