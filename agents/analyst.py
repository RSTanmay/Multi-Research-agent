from langchain_core.messages import SystemMessage, HumanMessage
from token_tracker import tracker
from config import llm


def analyst_agent(state):

    print("\n[ANALYST] Analyzing research findings...")

    research = state["research"]

    response = llm.invoke([

        SystemMessage(content="""
        You are an expert research analyst.

        Your responsibilities:

        1. Identify important patterns.
        2. Extract meaningful insights.
        3. Identify opportunities and challenges.
        4. Explain broader implications.
        5. Distinguish facts from interpretations.
        6. Return only 4 important insights.
        7. Avoid unnecessary details.
        """),

        HumanMessage(content=f"""
        Research Findings:

        {research}

        Analyze these findings.
        """)
    ])
    tracker.track("analyst", response)
   
    return {
    "analysis": response.content,
    
}