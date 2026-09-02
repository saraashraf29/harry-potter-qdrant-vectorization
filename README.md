# Harry Potter RAG Assistant ⚡

## Overview
A Retrieval-Augmented Generation (RAG) web application designed to answer questions exclusively from the Harry Potter book series. It features a smart routing system to handle retrieval, casual chitchat, and off-topic queries gracefully.

## Architecture Diagram
User (HTML/JS Frontend) -> FastAPI Backend -> Query Router (Groq) 
-> Vector Database (Qdrant Cloud) -> Context Retrieval -> LLM (Google Gemini) -> Answer.

## Tech Stack
* **Backend:** FastAPI, Python, Uvicorn, Pytest
* **Frontend:** HTML, CSS, JavaScript
* **AI/LLMs:** LangChain, Google Gemini, Groq
* **Vector Database:** Qdrant Cloud
* **Embeddings:** SentenceTransformers (`intfloat/multilingual-e5-large`)

## Evaluation Results (LLM-as-a-Judge)
The pipeline was rigorously tested using an LLM-as-a-Judge evaluator in our Jupyter Notebook. 
* **Average Score:** 5/5 across all test queries.
* **Groundedness:** 100% (All generated answers were successfully grounded strictly in the retrieved context).

## How to Run Locally
1. Clone the repository.
2. Create and activate a virtual environment: `python -m venv .venv`
3. Install requirements: `pip install -r requirements.txt`
4. Setup your `.env` file with API keys (Qdrant, Gemini, Groq).
5. Start the backend: `uvicorn rag_api:app --reload`
6. Open `index.html` using Live Server in VS Code.