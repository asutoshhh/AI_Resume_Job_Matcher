# AI Resume Job Matcher

An AI-powered application that analyzes a candidate's resume against a job description and identifies matching skills, missing skills, and resume-job similarity.

## Project Overview

The AI Resume Job Matcher helps job seekers understand how well their resume matches a particular job description.

It uses Natural Language Processing (NLP) and Machine Learning techniques to convert text into numerical vectors and calculate similarity using Cosine Similarity.

## Features

- Upload and analyze a resume.
- Enter a job description.
- Extract and preprocess text.
- Calculate resume-job similarity score.
- Identify matched skills.
- Identify missing skills.
- Display results through an interactive Streamlit interface.

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- NLP
- TF-IDF Vectorization
- Cosine Similarity

## How It Works

1. Upload your resume.
2. Enter the job description.
3. Extract text from the resume and job description.
4. Clean and preprocess the text.
5. Convert both documents into numerical vectors using TF-IDF.
6. Calculate similarity using Cosine Similarity.
7. Identify matched and missing skills.
8. Display the final results.

## Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/asutoshhh/AI_Resume_Job_Matcher.git
```

**2. Navigate to the project directory**

```bash
cd AI_Resume_Job_Matcher
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the virtual environment**

Windows:

```bash
venv\Scripts\activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Run the application**

```bash
streamlit run app.py
```

## Project Structure

```text
AI_Resume_Job_Matcher/
│
├── app.py
├── requirements.txt
├── utils/
│   ├── __init__.py
│   └── matcher.py
│
├── .gitignore
└── README.md
```

## Future Improvements

- Support multiple resume formats.
- Improve skill extraction.
- Integrate Generative AI for resume recommendations.
- Provide personalized suggestions to improve resume-job matching.

## Author

**Asutosh Pradhan**

GitHub: https://github.com/asutoshhh

---

If you find this project useful, feel free to give it a star!
