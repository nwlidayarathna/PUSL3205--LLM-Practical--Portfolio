
import os
import hashlib
import fitz

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


def calculate_file_hash(file_path):

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for block in iter(lambda: file.read(4096), b""):
            sha256.update(block)

    return sha256.hexdigest()


def ingest_pdf(file_path, vectorstore):

    if not os.path.exists(file_path):
        return "File does not exist."

    if not file_path.lower().endswith(".pdf"):
        return "Only PDF files are supported."

    file_hash = calculate_file_hash(file_path)

    existing = vectorstore.get(
        where={"file_hash": file_hash},
        limit=1
    )

    if existing["ids"]:
        return "This PDF has already been processed."

    pdf = fitz.open(file_path)

    documents = []

    for page_number, page in enumerate(pdf):

        text = page.get_text("text")

        if text.strip():

            documents.append(
                Document(
                    page_content=text,
                    metadata={
                        "source": os.path.basename(file_path),
                        "page": page_number,
                        "file_hash": file_hash
                    }
                )
            )

    pdf.close()

    if not documents:
        return "No readable PDF text found."

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(documents)

    ids = [
        f"{file_hash}_{index}"
        for index in range(len(chunks))
    ]

    vectorstore.add_documents(
        documents=chunks,
        ids=ids
    )

    return f"Processed {len(chunks)} chunks successfully."
