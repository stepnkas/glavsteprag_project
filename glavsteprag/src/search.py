from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_core.documents import Document


def load_documents(data_dir="data") -> list[Document]:

    documents = []
    data_path = Path(data_dir)

    if not data_path.exists():
        raise FileNotFoundError("Folder 'data' not found")

    for file in data_path.iterdir():

        if file.suffix == ".pdf":
            loader = PyPDFLoader(str(file))
            docs = loader.load()

        elif file.suffix in [".txt", ".md"]:
            loader = TextLoader(str(file), encoding="utf-8")
            docs = loader.load()

        else:
            continue

        for d in docs:
            d.metadata["source"] = file.name

        documents.extend(docs)

    return documents