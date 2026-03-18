from app.agent.graph import build_graph

graph = build_graph()

result = graph.invoke({
    "query": "Payment failed for ticket TCKT-123"
})

print(result["response"])