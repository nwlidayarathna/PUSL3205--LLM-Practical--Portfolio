
import os
import shutil
import gradio as gr

from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_chroma import Chroma

from ingest import ingest_pdf
from rag_pipeline import answer_question


PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))

PDF_DIR = os.path.join(PROJECT_DIR, "data", "pdfs")
CHROMA_DIR = os.path.join(PROJECT_DIR, "chroma_db")

os.makedirs(PDF_DIR, exist_ok=True)
os.makedirs(CHROMA_DIR, exist_ok=True)


embeddings = OllamaEmbeddings(
    model="qwen3-embedding:0.6b",
    base_url="http://127.0.0.1:11434"
)

vectorstore = Chroma(
    collection_name="pdf_documents",
    persist_directory=CHROMA_DIR,
    embedding_function=embeddings
)

llm = ChatOllama(
    model="llama3.2:3b",
    base_url="http://127.0.0.1:11434",
    temperature=0
)


def upload_documents(uploaded_files):

    if not uploaded_files:
        return "Please select PDF files."

    results = []

    for source_path in uploaded_files:

        filename = os.path.basename(source_path)
        destination = os.path.join(PDF_DIR, filename)

        if os.path.exists(destination):
            results.append(
                ingest_pdf(destination, vectorstore)
            )
            continue

        shutil.copy2(source_path, destination)

        results.append(
            ingest_pdf(destination, vectorstore)
        )

    return "\n".join(results)


def chat(message, history):

    answer, sources = answer_question(
        message,
        vectorstore,
        llm
    )

    if sources:
        answer += "\n\nSources:\n"
        answer += "\n".join(
            [f"- {source}" for source in sources]
        )

    return answer


with gr.Blocks(title="PDF RAG Assistant") as demo:

    gr.Markdown("# PDF-Based RAG Assistant")

    with gr.Tab("Upload PDFs"):

        file_input = gr.File(
            file_count="multiple",
            file_types=[".pdf"],
            type="filepath"
        )

        upload_button = gr.Button("Process PDFs")

        status = gr.Textbox(
            label="Upload Status",
            lines=5
        )

        upload_button.click(
            upload_documents,
            inputs=file_input,
            outputs=status
        )

    with gr.Tab("Ask Questions"):

        gr.ChatInterface(
            fn=chat,
            chatbot=gr.Chatbot(type="messages")
        )


demo.launch(share=True)
