from PyPDF2 import PdfReader

SKILLS = [
    "Python",
    "Django",
    "MySQL",
    "SQL",
    "Machine Learning",
    "Deep Learning",
    "Data Science",
    "Pandas",
    "NumPy",
    "HTML",
    "CSS",
    "JavaScript",
    "Bootstrap",
    "Git",
    "GitHub"
]

def extract_skills(resume_path):

    reader = PdfReader(resume_path)

    text = ""

    for page in reader.pages:
        text += page.extract_text()

    found_skills = []

    for skill in SKILLS:

        if skill.lower() in text.lower():

            found_skills.append(skill)

    return found_skills