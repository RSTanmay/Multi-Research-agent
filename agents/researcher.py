from langchain_core.messages import SystemMessage, HumanMessage
from token_tracker import tracker
from config import llm
from tools.web_search import web_search


def researcher_agent(state):

    print("\n[RESEARCHER] Searching the web...")

    query = state["messages"][-1].content

    search_results = web_search.invoke({
        "query": query
    })

    print("[RESEARCHER] Search completed!")

    response = llm.invoke([

        SystemMessage(content="""
        You are an expert research agent.

        Instructions:
        1. Analyze the search results.
        2. Extract the 4 most important facts.
        3. Use short bullet points.
        4. Include relevant source URLs.
        5. Avoid unnecessary information.
        6. Never invent facts.
        """),

        HumanMessage(content=f"""
        Research Topic: {query}

        Search Results:
        {search_results}

        Provide exactly 4 concise bullet points.
        """)
    ])
    tracker.track("researcher", response)
    
    return {
    "research": response.content,
    
}