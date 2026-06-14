
import pdfplumber


def extract_text(uploaded_file):

    text = ""

    try:

        with pdfplumber.open(uploaded_file) as pdf:

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:
                    text += page_text + " "

    except Exception as e:

        print("Error reading PDF:", e)

    return text.lower()


def extract_skills(text):

    skills_list = [

        # Programming
        "python",
        "java",
        "c++",
        "javascript",
        "html",
        "css",

        # Databases
        "sql",

        # AI / ML
        "machine learning",
        "deep learning",
        "artificial intelligence",
        "nlp",
        "tensorflow",
        "scikit-learn",

        # Data Science
        "data science",
        "pandas",
        "numpy",
        "tableau",
        "power bi",
        "excel",

        # Web Development
        "react",
        "node",
        "django",
        "flask",

        # Soft Skills
        "communication",
        "leadership",
        "problem solving",
        "teamwork",

        # Languages
        "english",
        "kannada"
    ]

    found_skills = []

    text = text.lower()

    for skill in skills_list:

        if skill in text:
            found_skills.append(skill)

    return found_skills

