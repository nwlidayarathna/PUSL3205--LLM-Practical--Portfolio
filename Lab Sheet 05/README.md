# Lab Sheet 05: Building a Retrieval-Augmented Generation (RAG) Pipeline

**Module:** PUSL3205 – Large Language Models and Generative AI

## 1. Objective

The objective of this practical was to develop a Retrieval-Augmented Generation (RAG) system that combines document retrieval with a Large Language Model to answer questions using information from uploaded documents.

The system was designed to retrieve relevant document content and provide context to the language model before generating an answer.

## 2. Technologies and Tools

The following technologies were used:

- Python
- Ollama
- Llama 3.2 3B – Language model
- Qwen3 Embedding 0.6B – Embedding model
- ChromaDB – Vector database
- LangChain
- PyMuPDF – PDF document processing
- Google Colab

## 3. Tasks and Implementation

The following activities were completed:

1. Configured the Google Colab environment.
2. Installed and configured the required Python libraries.
3. Installed and started the Ollama service.
4. Downloaded the Llama 3.2 3B language model.
5. Downloaded the Qwen3 Embedding 0.6B model.
6. Uploaded and loaded PDF documents for processing.
7. Extracted text content from the PDF documents.
8. Split the extracted text into smaller chunks using a text splitter.
9. Generated vector embeddings for the document chunks.
10. Stored the embeddings and document information in ChromaDB.
11. Implemented similarity-based document retrieval.
12. Retrieved relevant document chunks in response to user questions.
13. Passed the retrieved context to the language model.
14. Generated answers using the retrieved document information.
15. Tested the RAG system using different questions and examined the retrieved content.

## 4. RAG Architecture

The implemented RAG pipeline follows these main stages:

1. **Document Loading:** PDF documents are loaded into the system.
2. **Text Extraction:** Text is extracted from the uploaded documents.
3. **Text Chunking:** Extracted content is divided into smaller text segments.
4. **Embedding Generation:** The embedding model converts text chunks into vector representations.
5. **Vector Storage:** ChromaDB stores the embeddings and associated document information.
6. **Retrieval:** Relevant chunks are retrieved based on the user's question.
7. **Response Generation:** The retrieved context is supplied to the language model to generate a response.

## 5. Results and Evidence

The practical produced:

- Extracted document content
- Text chunks
- Generated document embeddings
- ChromaDB vector collection
- Retrieved document passages
- Answers generated using retrieved context

Screenshots should demonstrate document uploading, text processing, vector storage, retrieval results and generated responses.

## 6. Observations

The practical demonstrated how RAG can provide a language model with relevant external information when answering questions.

Unlike relying only on the model's pretrained knowledge, the RAG approach retrieves relevant information from the supplied document collection and uses it as context for response generation.

The quality of the generated answers depends on document quality, text chunking, embedding quality and retrieval relevance.

The system may still generate incorrect answers if the retrieved information is incomplete or irrelevant. Therefore, retrieved passages and their sources should be examined when evaluating responses.

## 7. Learning Outcomes

Through this practical, I gained experience in:

- Understanding Retrieval-Augmented Generation.
- Loading and processing PDF documents.
- Extracting and splitting document text.
- Generating vector embeddings.
- Using ChromaDB as a vector database.
- Implementing similarity-based retrieval.
- Integrating retrieved information with an LLM.
- Evaluating responses based on external document content.
- Understanding the limitations of RAG systems.

