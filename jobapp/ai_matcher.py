def calculate_match(user_skills, job_skills):

    user_skills = [skill.strip().lower()for skill in user_skills.split(',')]

    job_skills = [skill.strip().lower()for skill in job_skills.split(',')]

    matched = len(set(user_skills) &set(job_skills))

    total = len(job_skills)

    if total == 0:
        return 0

    return round((matched / total) * 100,2)