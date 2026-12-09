# Resume Analyzer & Candidate Matching System

A beginner-friendly Python and Streamlit project.

## Features
- Extract text from PDF resumes.
- Identify skills from a built-in skill list.
- Compare resume text with a job description using TF-IDF and cosine similarity.
- Show matched and missing skills.
- Rank multiple resumes and download a CSV report.

## Setup on Windows
1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. Open **Terminal > New Terminal**.
4. Create a virtual environment:

```powershell
python -m venv venv
```

5. Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt and run:

```cmd
venv\Scripts\activate.bat
```

6. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

7. Start the app:

```powershell
python -m streamlit run app.py
```

8. Paste a job description, upload PDF resumes, and click **Analyze Resumes**.

## About the score
The score is TF-IDF cosine similarity between the resume text and job description. It is a simple educational estimate, not a validated hiring score. You can edit the skill list in `app.py`.

## GitHub safety
Do not upload real resumes, personal candidate information, passwords, API keys, or your `venv` folder.
