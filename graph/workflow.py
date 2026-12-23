from langgraph.graph import StateGraph, START, END

from graph.state import ResearchState

from agents.researcher import researcher_agent
from agents.analyst import analyst_agent
from agents.fact_checker import fact_checker_agent
from agents.writer import writer_agent
from agents.reviewer import reviewer_agent


builder = StateGraph(ResearchState)


# Register agents
builder.add_node("researcher", researcher_agent)
builder.add_node("analyst", analyst_agent)
builder.add_node("fact_checker", fact_checker_agent)
builder.add_node("writer", writer_agent)
builder.add_node("reviewer", reviewer_agent)


# Sequential execution
builder.add_edge(START, "researcher")

builder.add_edge("researcher", "analyst")

builder.add_edge("analyst", "fact_checker")

builder.add_edge("fact_checker", "writer")

builder.add_edge("writer", "reviewer")

builder.add_edge("reviewer", END)


# Compile workflow
research_workflow = builder.compile()