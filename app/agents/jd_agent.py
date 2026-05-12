from app.services.lc_llm_service import extract_resume_data

def jd_agent(state):
    jd_text = state["jd_text"]

    parsed_jd = extract_resume_data(jd_text)

    state["jd_data"] = parsed_jd

    return state