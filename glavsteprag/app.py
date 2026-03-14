import streamlit as st
from src.check import get_rag_chain

st.title("Чат-бот по конспектам")

rag = get_rag_chain()

question = st.text_input("Введите вопрос")

if question:

    with st.spinner("Поиск ответа..."):
        answer = rag(question)

    st.write(answer)