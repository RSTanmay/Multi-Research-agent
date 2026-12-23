from langgraph.graph import MessagesState
from typing import Optional


class ResearchState(MessagesState):

    research: Optional[str] = None
    analysis: Optional[str] = None
    fact_check: Optional[str] = None
    draft: Optional[str] = None

    feedback: Optional[str] = None
    review_status: Optional[str] = None