from langchain_core.messages import SystemMessage, HumanMessage
from token_tracker import tracker
from config import llm


def writer_agent(state):

    print("\n[WRITER] Preparing research report...")

    research = state["research"]
    analysis = state["analysis"]
    fact_check = state["fact_check"]

    feedback = state.get("feedback") or "No previous feedback."

    response = llm.invoke([

        SystemMessage(content="""
        You are a professional research report writer.

        Instructions:

        1. Use the research findings and analysis.
        2. Respect the fact-checking results.
        3. Do not present unsupported claims as facts.
        4. Create a suitable title.
        5. Organize information into clear sections.
        6. Keep the report concise and informative.
        7. Include relevant source URLs.
        8. Follow reviewer feedback when provided.
        9. Do not invent information.
        """),

        HumanMessage(content=f"""
        RESEARCH:
        {research}

        ANALYSIS:
        {analysis}

        FACT CHECK:
        {fact_check}

        REVIEWER FEEDBACK:
        {feedback}

        Prepare the research report.
        """)
    ])

    tracker.track("writer", response)
    print("\n[DEBUG] DATA RECEIVED BY WRITER:")

   
    
    return {
        "draft": response.content,
        "feedback": None,
        "review_status": None
    }