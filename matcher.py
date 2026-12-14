import re

SKILLS = ("Python", "Java", "JavaScript", "TypeScript", "HTML", "CSS", "SQL", "MySQL", "PostgreSQL", "MongoDB", "React", "Angular", "Node.js", "Spring Boot", "Django", "Flask", "FastAPI", "REST API", "Git", "GitHub", "Docker", "Kubernetes", "AWS", "Azure", "Linux", "Pandas", "NumPy", "Excel", "Power BI", "Tableau", "Machine Learning", "Data Analysis", "C++", "C#", "Communication", "Leadership", "Testing", "Agile", "Figma", "Streamlit")

def extract_skills(text, skills=SKILLS):
    return {skill for skill in skills if re.search(
        r"(?<![\w+#])" + re.escape(skill) + r"(?![\w+#])",
        text, re.IGNORECASE)}

def analyze(resume, description, skills=SKILLS):
    required = extract_skills(description, skills)
    matched = required & extract_skills(resume, skills)
    return {"matched": sorted(matched), "missing": sorted(required - matched),
            "total": len(required),
            "score": round(100 * len(matched) / len(required), 1) if required else None}
