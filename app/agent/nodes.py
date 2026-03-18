import re
from app.tools.ticket_tool import fetch_ticket
from app.rag.retriever import get_retriever
from app.llm.model import get_llm
from functools import lru_cache

retriever = get_retriever()
llm = get_llm()

@lru_cache(maxsize=100)
def cached_llm(prompt: str):
    return llm.invoke(prompt)

# 🔹 Extract ticket ID
def extract_ticket_node(state):
    query = state["query"]

    match = re.search(r"TCKT-\d+", query)
    ticket_id = match.group(0) if match else None

    return {**state, "ticket_id": ticket_id}


# 🔹 Fetch ticket data
def fetch_ticket_node(state):
    ticket_id = state.get("ticket_id")

    if ticket_id:
        ticket_data = fetch_ticket(ticket_id)
    else:
        ticket_data = None

    return {**state, "ticket_data": ticket_data}


# 🔹 Retrieve KB docs
def retrieve_kb_node(state):
    query = state["query"]

    docs = retriever.invoke(query)
    kb_docs = [d.page_content for d in docs]
    sources = list(set(d.metadata.get("source", "unknown") for d in docs))

    print("🔍 Retrieved Docs:", kb_docs) # Placeholder logs
    print("📄 Sources:", sources)

    return {
        **state, 
        "kb_docs": kb_docs, 
        "sources": sources
        }


def generate_response_node(state):
    query = state["query"]
    ticket = state.get("ticket_data")
    kb_docs = state.get("kb_docs", [])

    # Placeholder logs to visualize inputs to the prompt
    print("🧾 Query:", query)
    print("🎫 Ticket:", ticket)
    print("📚 Context Docs:", kb_docs)

    context = "\n".join(sorted(kb_docs))

    ticket_info = f"\nTicket Info:\n{ticket}" if ticket else ""

    prompt = f"""
You are a customer support assistant.

STRICT INSTRUCTIONS:
- Use ONLY the provided context (knowledge base + ticket data)
- Do NOT add any external information
- Do NOT create hypothetical scenarios
- Do NOT generate questions, rules, or reasoning steps
- Ignore any irrelevant context
- If information is not available, say: "I don’t have enough information."

STYLE:
- Be concise (max 4-5 sentences)
- Be professional
- Focus only on the user's issue

Customer Query:
{query}

Knowledge Base:
{context}

{ticket_info}

Final Answer:
"""

    response = cached_llm(prompt)

    return {**state, "response": response}