🧠 AI Resume Screening System
📄 Overview

AI Resume Screening System is a web-based application that automatically analyzes and ranks candidate resumes against a given Job Description (JD) using Natural Language Processing (NLP) and Machine Learning techniques.

It extracts text from PDF resumes, cleans and vectorizes it using TF-IDF, computes cosine similarity with the job description, and outputs a fit score (0–100) along with skill matches and missing skills.
The platform provides a simple Django web interface for recruiters to upload JDs, evaluate resumes, and view ranked candidates.

🚀 Features
Category	Description
Text Extraction	Extracts text from PDF resumes using pdfplumber.
Text Processing	Cleans text, removes stopwords and punctuation.
Similarity Engine	Uses TF-IDF + Cosine Similarity to score each resume vs JD.
Skill Analysis	Detects matched and missing skills; computes skill coverage %.
Candidate Ranking	Categorizes resumes as Strong / Average / Weak.
Recruiter Dashboard	View all candidates per job, sorted by score.
Export Feature	Export all candidates and scores as CSV.
Responsive UI	Built with Bootstrap 5 for clean, modern design.
🏗️ Project Architecture
ai_resume_screening/
├── manage.py
├── ai_resume_screening/
│   ├── settings.py
│   ├── urls.py
│   └── ...
└── screening/
    ├── models.py          # Job, ResumeRecord, SkillMatch
    ├── forms.py           # Upload form
    ├── views.py           # Core logic + export view
    ├── urls.py
    ├── utils/
    │   └── resume_model.py  # TF-IDF, similarity, skill analysis
    ├── templates/
    │   └── screening/
    │       ├── base.html
    │       ├── upload_resume.html
    │       ├── result.html
    │       └── job_resumes.html
    ├── static/
    │   └── screening/css/styles.css
    └── templatetags/
        └── form_extras.py

⚙️ Tech Stack
Layer	Technology
Language	Python 3.10+
Framework	Django 5.x
Machine Learning / NLP	scikit-learn, TF-IDF, cosine similarity
PDF Parsing	pdfplumber
Frontend	HTML5, Bootstrap 5, CSS
Database	SQLite (default) / MySQL (optional)
🧩 Requirements

Create a requirements.txt:

Django==5.0.0
scikit-learn
pdfplumber
nltk


Install dependencies:

pip install -r requirements.txt

🔧 Setup & Installation

Clone or Download Repository

git clone https://github.com/yourusername/ai-resume-screening.git
cd ai-resume-screening


Create Virtual Environment

python -m venv venv
venv\Scripts\activate     # (Windows)
# or
source venv/bin/activate  # (Mac/Linux)


Install Dependencies

pip install -r requirements.txt


Run Migrations

python manage.py makemigrations
python manage.py migrate


Start Server

python manage.py runserver


Open Browser

http://127.0.0.1:8000/

🧠 How It Works

Input

Recruiter pastes Job Description text.

Uploads Resume (PDF).

Optionally adds candidate details.

Processing

Extracts and cleans text.

Vectorizes JD and resume using TF-IDF.

Computes cosine similarity → fit score (0–100).

Extracts key skills from both.

Identifies matched and missing skills.

Output

Displays:

Fit Score + Category (Strong/Average/Weak)

Matched skills with frequency

Missing skills from JD

Skills coverage percentage

Stores results in DB.

Recruiter can export all results as CSV.

📊 Example Output

Job Description

Looking for Python Django Developer with REST APIs, SQL, and Docker experience.

Resume Extracted Text

Developed backend APIs using Django REST Framework, used MySQL, Dockerized deployment.

Metric	Output
Fit Score	78 / 100
Category	Strong
Matched Skills	Python, Django, REST API, MySQL, Docker
Missing Skills	(none)
Skills Coverage	100%
🧾 Database Schema Summary
Model	Description	Key Fields
Job	Stores job description text	title, jd_text
ResumeRecord	Stores each resume’s score & metadata	job, score, category, resume_file
SkillMatch	Stores matched skill-frequency per resume	resume_record, skill, frequency
🖥️ Project Screens

1️⃣ Upload Page

Form for JD + Resume upload.

2️⃣ Result Page

Shows score, matched/missing skills, JD, and extracted text.

3️⃣ Recruiter Dashboard

Table of all candidates for a job, sorted by score + CSV export button.

💡 Future Improvements

Integrate spaCy or BERT embeddings for semantic matching.

Add OCR for scanned PDF resumes (using pytesseract).

Auto-extract candidate name, email, and phone from resume text.

Support multiple job openings with analytics dashboard.

Add authentication for recruiters and admins.

🧍 Author

Marshall (Your Name)
📧 Email: [your.email@example.com
]
💼 Role: Python/Django + AI Developer
🌐 LinkedIn: linkedin.com/in/yourprofile

🧾 License

This project is open-source under the MIT License.

⚡ Quick Demo

Run locally:

python manage.py runserver


Then open:
👉 http://127.0.0.1:8000/

Upload a sample resume and job description — your result should show a similarity score, matched skills, and missing skills.