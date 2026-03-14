from langchain_core.prompts import ChatPromptTemplate
from src.retriever import get_retriever
from src.llm import get_llm

SYSTEM_PROMPT = """
Ты помощник по учебным материалам.
Используй только данный контекст.
Контекст:
{context}
Вопрос: {question}
"""

def format_docs(docs):
    text = []
    for doc in docs:
        source = doc.metadata.get("source", "unknown")
        page = doc.metadata.get("page", "?")
        text.append(
            f"[Файл: {source}, стр. {page}]\n{doc.page_content}"
        )
    return "\n\n".join(text)
def get_rag_chain():
    retriever = get_retriever()
    llm = get_llm()
    prompt = ChatPromptTemplate.from_template(SYSTEM_PROMPT)
    def rag(question):
        docs = retriever.invoke(question)
        context = format_docs(docs)
        response = llm.invoke(
            prompt.format(
                context=context,
                question=question
            )
        )
        return response
    return rag