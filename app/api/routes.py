from fastapi import APIRouter
from app.api.schemas import ChatRequest, ChatResponse
from app.agent.graph import build_graph

router = APIRouter()

graph = build_graph()

@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    result = graph.invoke({
        "query": request.query
    })

    return ChatResponse(
        response=result["response"],
        sources=result.get("sources", [])
    )