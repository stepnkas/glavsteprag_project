from langchain_chroma import Chroma
from src.embeddings import get_embeddings

CHROMA_DIR = "chroma_db"

def create_vector(chunks):

    vector = Chroma.from_documents(
        documents=chunks,
        embedding=get_embeddings(),
        persist_directory=CHROMA_DIR,
        collection_name="course_notes"
    )

    return vector

def load_vector():

    return Chroma(
        persist_directory=CHROMA_DIR,
        embedding_function=get_embeddings(),
        collection_name="course_notes"
    )