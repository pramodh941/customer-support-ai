from typing import TypedDict, Optional, List

class AgentState(TypedDict):
    query: str
    ticket_id: Optional[str]
    ticket_data: Optional[dict]
    kb_docs: List[str]
    sources: List[str]
    response: Optional[str]