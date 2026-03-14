from src.vector import load_vector

def get_retriever():

    vectorstore = load_vector()

    return vectorstore.as_retriever(
        search_kwargs={"k": 3}
    )