from langchain_core.messages import SystemMessage, HumanMessage
from token_tracker import tracker
from config import llm
from tools.web_search import web_search


def fact_checker_agent(state):

    print("\n[FACT CHECKER] Verifying research claims...")

    query = state["messages"][-1].content

    research = state["research"]

    verification_results = web_search.invoke({
        "query": f"Verify important facts and recent information about {query}"
    })

    response = llm.invoke([

        SystemMessage(content="""
        You are a professional fact-checking agent.

        Your responsibilities:

        1. Compare research claims with verification results.
        2. Identify supported claims.
        3. Identify questionable or unsupported claims.
        4. Highlight outdated information.
        5. Never label a claim verified without sufficient evidence.
        6. Keep your output concise.
        """),

        HumanMessage(content=f"""
        Original Research:

        {research}

        Independent Search Results:

        {verification_results}

        Verify the important claims.
        """)
    ])
    tracker.track("fact_checker", response)
   
    return {
    "fact_check": response.content,
    
}