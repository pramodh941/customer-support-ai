from app.rag.retriever import get_retriever

retriever = get_retriever()

docs = retriever.invoke("payment failed refund")

for d in docs:
    print(d.page_content)
    print("----")