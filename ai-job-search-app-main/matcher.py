
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from langchain_text_splitters import RecursiveCharacterTextSplitter


def extract_skills(text):

    skills_list = [
        "python",
        "java",
        "sql",
        "machine learning",
        "data science",
        "artificial intelligence",
        "deep learning",
        "nlp",
        "tensorflow",
        "pandas",
        "numpy",
        "scikit-learn",
        "power bi",
        "excel",
        "tableau",
        "django",
        "flask",
        "react",
        "javascript",
        "communication",
        "leadership",
        "problem solving"
    ]

    found = []

    text = text.lower()

    for skill in skills_list:
        if skill in text:
            found.append(skill)

    return found


def match_jobs(resume_text, jobs):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    resume_chunks = splitter.split_text(resume_text)

    resume_processed = " ".join(resume_chunks)

    resume_skills = extract_skills(resume_processed)

    for job in jobs:

        job_title = job.get("title", "")
        job_description = job.get("description", "")

        job_text = f"{job_title} {job_description}"

        tfidf = TfidfVectorizer(stop_words="english")

        tfidf_matrix = tfidf.fit_transform([
            resume_processed,
            job_text
        ])

        similarity_score = cosine_similarity(
            tfidf_matrix[0:1],
            tfidf_matrix[1:2]
        )[0][0]

        matched_skills = []

        for skill in resume_skills:

            if skill.lower() in job_text.lower():
                matched_skills.append(skill)

        job["match_score"] = round(similarity_score * 100, 2)

        job["matched_skills"] = matched_skills

    jobs = sorted(
        jobs,
        key=lambda x: x.get("match_score", 0),
        reverse=True
    )

    return jobs

