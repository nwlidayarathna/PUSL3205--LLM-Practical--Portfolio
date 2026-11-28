
def answer_question(question, vectorstore, llm):

    if not question.strip():
        return "Please enter a question.", []

    stored_data = vectorstore.get()

    if not stored_data["ids"]:
        return "Please upload PDF documents first.", []

    retriever = vectorstore.as_retriever(
        search_kwargs={"k": 4}
    )

    documents = retriever.invoke(question)

    if not documents:
        return "No relevant information found.", []

    context_parts = []
    sources = []

    for doc in documents:

        source = doc.metadata.get("source", "Unknown")
        page = doc.metadata.get("page")

        if page is not None:
            source_info = f"{source}, Page {int(page) + 1}"
        else:
            source_info = source

        context_parts.append(
            f"Source: {source_info}\n"
            f"Content: {doc.page_content}"
        )

        if source_info not in sources:
            sources.append(source_info)

    context = "\n\n".join(context_parts)

    prompt = f"""
Answer using only the retrieved context.

If the context does not contain the answer,
state that the information is unavailable.

Do not invent information.

CONTEXT:
{context}

QUESTION:
{question}

ANSWER:
"""

    response = llm.invoke(prompt)

    return response.content, sources
