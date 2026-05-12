from app.services.lc_llm_service import extract_resume_data

def resume_agent(state):
    resume_text = state["resume_text"]

    parsed_data = extract_resume_data(resume_text)

    state["resume_data"] = parsed_data

    return state