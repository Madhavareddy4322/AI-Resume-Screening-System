import pdfplumber
import re
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Basic stopwords (you can extend or swap with NLTK later)
BASIC_STOPWORDS = set([
    'the', 'is', 'in', 'at', 'on', 'a', 'an', 'and', 'or', 'of', 'for', 'to', 'with'
])

# Default skill dictionary you care about
DEFAULT_SKILLS = [
    'python', 'django', 'flask', 'machine learning', 'deep learning',
    'sql', 'mysql', 'postgresql', 'rest api', 'apis', 'javascript',
    'react', 'html', 'css', 'git', 'docker'
]


def extract_text_from_pdf(file_obj) -> str:
    """
    Extract raw text from a PDF using pdfplumber.
    file_obj is Django's UploadedFile or a file-like object.
    """
    text = ""
    with pdfplumber.open(file_obj) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text


def clean_text(text: str) -> str:
    """
    Lowercase, remove punctuation, remove basic stopwords.
    """
    text = text.lower()
    text = re.sub(r'\s+', ' ', text)
    text = text.translate(str.maketrans('', '', string.punctuation))
    tokens = text.split()
    tokens = [t for t in tokens if t not in BASIC_STOPWORDS]
    return " ".join(tokens)


def compute_similarity_score(jd_text: str, resume_text: str) -> float:
    """
    Compute cosine similarity between JD and resume using TF-IDF.
    Returns a score between 0.0 and 1.0.
    """
    jd_clean = clean_text(jd_text)
    resume_clean = clean_text(resume_text)
    corpus = [jd_clean, resume_clean]

    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(corpus)
    jd_vec = tfidf_matrix[0:1]
    resume_vec = tfidf_matrix[1:2]

    sim = cosine_similarity(jd_vec, resume_vec)[0][0]
    return float(sim)


def categorize_score(score: float) -> str:
    """
    Convert similarity score [0,1] into a category label.
    """
    if score >= 0.7:
        return "STRONG"
    elif score >= 0.4:
        return "AVERAGE"
    else:
        return "WEAK"


def analyze_skills(jd_text: str, resume_text: str, skill_list=None):
    """
    Analyze skills in JD and resume.

    Returns:
      - matched_skills: list[(skill, frequency_in_resume)]
      - missing_skills: list[skill]  # skills required by JD but not found in resume
      - coverage: float  # 0–1, how many JD skills are covered by resume
    """
    if skill_list is None:
        skill_list = DEFAULT_SKILLS

    jd_clean = clean_text(jd_text)
    resume_clean = clean_text(resume_text)

    jd_skills = []
    matched = []

    for skill in skill_list:
        s = skill.lower()

        in_jd = s in jd_clean
        count_resume = resume_clean.count(s)

        if in_jd:
            jd_skills.append(skill)

        if count_resume > 0:
            matched.append((skill, count_resume))

    # Skills required in JD but not present in resume
    matched_skill_names = {skill for skill, _ in matched}
    missing_skills = [s for s in jd_skills if s not in matched_skill_names]

    # Coverage = how many JD skills are covered by resume
    if jd_skills:
        covered = [s for s in jd_skills if s in matched_skill_names]
        coverage = len(covered) / len(jd_skills)
    else:
        coverage = 0.0

    # Sort matched skills by frequency desc
    matched_sorted = sorted(matched, key=lambda x: x[1], reverse=True)

    return matched_sorted, missing_skills, float(coverage)


def evaluate_resume(jd_text: str, pdf_file_obj):
    """
    Main function consumed by views.py.

    Returns dict:
        raw_score: similarity (0–1)
        score_0_100: similarity * 100 (int)
        category: STRONG / AVERAGE / WEAK
        matched_skills: list[(skill, freq)]
        missing_skills: list[skill]
        skills_coverage_percent: int 0–100
        resume_text: extracted text (string)
    """
    resume_raw_text = extract_text_from_pdf(pdf_file_obj)

    if not resume_raw_text.strip():
        # PDF had no text (likely scanned)
        return {
            'raw_score': 0.0,
            'score_0_100': 0,
            'category': 'WEAK',
            'matched_skills': [],
            'missing_skills': [],
            'skills_coverage_percent': 0,
            'resume_text': ''
        }

    # 1) Similarity
    sim_score = compute_similarity_score(jd_text, resume_raw_text)
    category = categorize_score(sim_score)

    # 2) Skills coverage
    matched_skills, missing_skills, coverage = analyze_skills(jd_text, resume_raw_text)
    coverage_percent = int(coverage * 100)

    return {
        'raw_score': sim_score,
        'score_0_100': int(sim_score * 100),
        'category': category,
        'matched_skills': matched_skills,
        'missing_skills': missing_skills,
        'skills_coverage_percent': coverage_percent,
        'resume_text': resume_raw_text
    }
