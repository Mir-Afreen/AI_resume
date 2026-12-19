SKILLS = [
    "Python", "Java", "C++", "JavaScript",
    "React", "Django", "Flask", "FastAPI",
    "SQL", "MySQL", "MongoDB", "Pandas",
    "NumPy", "Matplotlib", "Scikit-learn",
    "Machine Learning", "Deep Learning",
    "NLP", "TensorFlow", "PyTorch",
    "Neural Networks", "Data Analysis",
    "Power BI", "Excel", "Git", "GitHub",
    "REST API", "Docker"
]


def extract_skill(cleaned_text, skills):
    skill_list = []
    for skill in skills:

        if skill.lower() in cleaned_text:
            skill_list.append(skill)

    return skill_list