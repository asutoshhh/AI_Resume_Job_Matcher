from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
def calculate_similarity(resume_text,job_description):
    documents=[resume_text,job_description]
    vectorizer=TfidfVectorizer()
    tfidf_matrix=vectorizer.fit_transform(documents)
    similarity=cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )
    score=float(similarity[0][0]*100)
    return round(score,2)
def match_skills(resume_skills, job_skills):
    resume_skills=set(resume_skills)
    job_skills=set(job_skills)
    matched_skills=resume_skills & job_skills
    missinng_skill=job_skills-resume_skills
    return list(matched_skills),list(missinng_skill)
SKILLS = [
    "python",
    "java",
    "sql",
    "excel",
    "power bi",
    "machine learning",
    "deep learning",
    "pandas",
    "numpy",
    "matplotlib",
    "seaborn",
    "scikit-learn",
    "tensorflow",
    "pytorch",
    "nlp",
    "data analysis",
    "statistics",
    "streamlit",
    "git",
    "github"
]
def extract_skills(text):
    text=text.lower()
    found_skill=[]
    for skill in SKILLS:
        if skill in text:
            found_skill.append(skill)
    return found_skill
def analyze_resume(resume_text,job_description):
    similarity_score=calculate_similarity(resume_text,job_description)
    resume_skill=extract_skills(resume_text)
    job_skills=extract_skills(job_description)
    matched_skills, missing_skills=match_skills(resume_skill,job_skills)
    return{
        "similarity_score":similarity_score,
        "matched_skills":matched_skills,
       "missing_skills":missing_skills
    }
