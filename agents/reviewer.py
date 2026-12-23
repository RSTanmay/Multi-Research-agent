from langchain_core.messages import SystemMessage, HumanMessage
from token_tracker import tracker
from config import llm


def reviewer_agent(state):

    print("\n[REVIEWER] Evaluating research report...")

    draft = state["draft"]

    response = llm.invoke([

        SystemMessage(content="""
        You are a strict research report reviewer.

        Evaluate the report based on:

        1. Accuracy
        2. Clarity
        3. Completeness
        4. Logical organization
        5. Use of evidence

        If the report is satisfactory, your FIRST line
        must be exactly:

        APPROVED

        Otherwise, your FIRST line must be exactly:

        REVISE

        If revision is needed, explain the most important
        improvements briefly.
        """),

        HumanMessage(content=f"""
        Review this report:

        {draft}
        """)
    ])

    tracker.track("reviewer", response)

    review = response.content.strip()

    first_line = review.splitlines()[0].strip().upper()

    if first_line == "APPROVED":

        print("[REVIEWER] Report approved!")

        return {
            "review_status": "APPROVED",
            "feedback": None
        }

    elif first_line == "REVISE":

        print("[REVIEWER] Revision requested!")

        revision_count = state.get("revision_count", 0) + 1

        feedback = "\n".join(review.splitlines()[1:]).strip()

        return {
            "review_status": "REVISE",
            "feedback": feedback,
            "revision_count": revision_count
        }

    else:

        print("[REVIEWER] Invalid review response!")

        return {
            "review_status": "REVISE",
            "feedback": "Please review the report again and provide a clear approval or revision decision.",
            
        }