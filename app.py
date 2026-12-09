import re
import pandas as pd
import streamlit as st
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="Resume Analyzer", page_icon="📄", layout="wide")

SKILLS = ["python", "java", "c", "c++", "javascript", "html", "css", "react",
"node.js", "sql", "mysql", "machine learning", "deep learning", "nlp",
"artificial intelligence", "data analysis", "pandas", "numpy", "matplotlib",
"seaborn", "scikit-learn", "tensorflow", "pytorch", "flask", "django",
"streamlit", "git", "github", "excel", "power bi", "tableau", "aws",
"data structures", "algorithms", "communication", "problem solving"]

def extract_pdf_text(file):
    reader = PdfReader(file)
    return "\n".join(page.extract_text() or "" for page in reader.pages).strip()

def find_skills(text):
    text = re.sub(r"\s+", " ", text.lower())
    found = []
    for skill in SKILLS:
        pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"
        if re.search(pattern, text):
            found.append(skill)
    return sorted(set(found))

def similarity(resume, job):
    vectorizer = TfidfVectorizer(stop_words="english")
    vectors = vectorizer.fit_transform([resume, job])
    return round(float(cosine_similarity(vectors[0:1], vectors[1:2])[0][0]) * 100, 2)

st.title("📄 Resume Analyzer & Candidate Matching System")
st.write("Upload PDF resumes, compare them with a job description, and review skills and matching scores.")
st.info("This is a learning/demo tool. A similarity score is not a hiring decision.")

job = st.text_area("Paste the job description", height=170)
uploads = st.file_uploader("Upload PDF resumes", type=["pdf"], accept_multiple_files=True)

if st.button("Analyze Resumes", type="primary"):
    if not job.strip():
        st.error("Please enter a job description.")
    elif not uploads:
        st.error("Please upload at least one PDF.")
    else:
        rows = []
        for file in uploads:
            try:
                resume = extract_pdf_text(file)
                if not resume:
                    st.warning(f"No selectable text found in {file.name}. It may be a scanned PDF.")
                    continue
                resume_skills = set(find_skills(resume))
                job_skills = set(find_skills(job))
                matched = sorted(resume_skills & job_skills)
                missing = sorted(job_skills - resume_skills)
                score = similarity(resume, job)
                rows.append({"Resume": file.name, "Matching Score (%)": score,
                             "Matched Skills": ", ".join(matched) or "None found",
                             "Missing Skills": ", ".join(missing) or "None found"})
                with st.expander(f"{file.name} — {score}% match"):
                    st.metric("Text similarity", f"{score}%")
                    left, right = st.columns(2)
                    left.markdown("**Matched skills**")
                    left.write(", ".join(matched) or "None detected")
                    right.markdown("**Missing skills**")
                    right.write(", ".join(missing) or "None detected")
                    with st.expander("View extracted text"):
                        st.text(resume)
            except Exception as e:
                st.error(f"Could not read {file.name}: {e}")

        if rows:
            result = pd.DataFrame(rows).sort_values("Matching Score (%)", ascending=False)
            st.subheader("Candidate ranking")
            st.dataframe(result, use_container_width=True, hide_index=True)
            st.download_button("Download results as CSV",
                result.to_csv(index=False).encode("utf-8"),
                "candidate_results.csv", "text/csv")

st.caption("Privacy: use sample or consented resumes. Never publish personal candidate information on GitHub.")
