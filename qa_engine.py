from langchain_ollama import OllamaLLM

def ask_question(vectorstore, query):
    retriever = vectorstore.as_retriever()
    docs = retriever.invoke(query)

    context = "\n".join([doc.page_content for doc in docs])

    llm = OllamaLLM(model="llama3")

    prompt = f"""
    You are a personal knowledge assistant.

    Use the following notes to answer:

    {context}

    Question:
    {query}

    Answer clearly:
    """

    return llm.invoke(prompt)