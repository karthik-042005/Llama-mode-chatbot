import streamlit as st
from chatbot import ask_llama

st.set_page_config(
    page_title="Karthik Sweets AI",
    page_icon="🍬",
    layout="wide"
)

st.title("🍬 Karthik Sweets AI Assistant")
st.caption("Ask anything about our sweets, delivery, offers and services.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

question = st.chat_input("Ask about Karthik Sweets...")

if question:
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.write(question)

    answer = ask_llama(question)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    with st.chat_message("assistant"):
        st.write(answer)