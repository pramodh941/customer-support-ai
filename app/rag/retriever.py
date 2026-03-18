#from langchain_community.vectorstores import Chroma
from langchain_chroma import Chroma
from app.rag.embeddings import get_embeddings

CHROMA_PATH = "data/chroma_db"

def get_retriever():
    db = Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=get_embeddings()
    )

    return db.as_retriever(search_kwargs={"k": 3})