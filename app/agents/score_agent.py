def score_agent(state):

    matched = len(
        state["match_result"]["matched_skills"]
    )

    total = len(
        state["jd_data"].get("skills", [])
    )

    score = 0

    if total > 0:
        score = round((matched / total) * 100, 2)

    state["score"] = score

    return state