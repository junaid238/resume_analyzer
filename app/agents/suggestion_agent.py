def suggestion_agent(state):

    missing_skills = state["match_result"]["missing_skills"]

    suggestions = []

    for skill in missing_skills:
        suggestions.append(
            f"Consider adding or learning {skill}"
        )

    state["suggestions"] = suggestions

    return state