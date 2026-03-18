from langgraph.graph import StateGraph, END
from app.agent.state import AgentState
from app.agent.nodes import (
    extract_ticket_node,
    fetch_ticket_node,
    retrieve_kb_node,
    generate_response_node,
)

def build_graph():
    builder = StateGraph(AgentState)

    builder.add_node("extract_ticket", extract_ticket_node)
    builder.add_node("fetch_ticket", fetch_ticket_node)
    builder.add_node("retrieve_kb", retrieve_kb_node)
    builder.add_node("generate_response", generate_response_node)

    builder.set_entry_point("extract_ticket")

    builder.add_edge("extract_ticket", "fetch_ticket")
    builder.add_edge("fetch_ticket", "retrieve_kb")
    builder.add_edge("retrieve_kb", "generate_response")
    builder.add_edge("generate_response", END)

    return builder.compile()