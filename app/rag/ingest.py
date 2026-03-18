import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
#from langchain_community.vectorstores import Chroma
from langchain_chroma import Chroma

from app.rag.embeddings import get_embeddings

DATA_PATH = "data/kb"
CHROMA_PATH = "data/chroma_db"

def ingest_documents():
    documents = []

    for file in os.listdir(DATA_PATH):
        if file.endswith(".txt"):
            loader = TextLoader(os.path.join(DATA_PATH, file))
            docs = loader.load()

            for d in docs:
                d.metadata["source"] = file  # Add source metadata
            
            documents.extend(docs)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = splitter.split_documents(documents)

    db = Chroma.from_documents(
        chunks,
        embedding=get_embeddings(),
        persist_directory=CHROMA_PATH
    )

    # db.persist() # Chroma auto-persists
    print("✅ Ingestion complete. Stored in Chroma.")

if __name__ == "__main__":
    ingest_documents()