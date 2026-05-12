def match_agent(state):

    resume_skills = set(
        skill.lower()
        for skill in state["resume_data"].get("skills", [])
    )

    jd_skills = set(
        skill.lower()
        for skill in state["jd_data"].get("skills", [])
    )

    matched = list(resume_skills.intersection(jd_skills))
    missing = list(jd_skills - resume_skills)

    state["match_result"] = {
        "matched_skills": matched,
        "missing_skills": missing
    }

    return state