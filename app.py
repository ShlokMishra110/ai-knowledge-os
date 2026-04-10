import streamlit as st
from loader import load_text
from embedder import create_vector_store
from qa_engine import ask_question

st.title("🧠 AI Knowledge OS")

# Input notes
notes = st.text_area("Enter your notes")

if st.button("Store Knowledge"):
    docs = load_text(notes)
    vectorstore = create_vector_store(docs)

    st.session_state.vectorstore = vectorstore
    st.success("Knowledge stored!")

# Ask questions
if "vectorstore" in st.session_state:
    query = st.text_input("Ask your knowledge")

    if st.button("Ask"):
        answer = ask_question(st.session_state.vectorstore, query)
        st.write(answer)