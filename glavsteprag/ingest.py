import shutil
from pathlib import Path

from src.search import load_documents
from src.chunk import split_documents
from src.vector import create_vector, CHROMA_DIR


def main():
    print("Loading documents...")
    docs = load_documents()
    print("Chunkig...")
    chunks = split_documents(docs)
    if Path(CHROMA_DIR).exists():
        shutil.rmtree(CHROMA_DIR)
    print("Creating vector store...")
    create_vector(chunks)
    print("Done")


if __name__ == "__main__":
    main()