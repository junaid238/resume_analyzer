from langgraph.graph import StateGraph

from app.agents.resume_agent import resume_agent
from app.agents.jd_agent import jd_agent
from app.agents.match_agent import match_agent
from app.agents.score_agent import score_agent
from app.agents.suggestion_agent import suggestion_agent

# Create graph
graph = StateGraph(dict)

# Add nodes
graph.add_node("resume_agent", resume_agent)
graph.add_node("jd_agent", jd_agent)
graph.add_node("match_agent", match_agent)
graph.add_node("score_agent", score_agent)
graph.add_node("suggestion_agent", suggestion_agent)

# Define flow
graph.set_entry_point("resume_agent")

graph.add_edge("resume_agent", "jd_agent")
graph.add_edge("jd_agent", "match_agent")
graph.add_edge("match_agent", "score_agent")
graph.add_edge("score_agent", "suggestion_agent")

# Compile graph
workflow = graph.compile()