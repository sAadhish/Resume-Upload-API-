def analyze_resume(text):
    text = text.lower()
    skills = ["python", "sql", "excel", "machine learning", "ai"]
    found_skill =[]

    for skill in skills:
        if skill in text:
            found_skill.append(skill)

    score = len(found_skill)

    return {
        "skills_found": found_skill,
        "score": score
    }