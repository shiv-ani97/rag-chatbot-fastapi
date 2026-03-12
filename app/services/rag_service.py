from dotenv import load_dotenv
from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")

from app.utils.file_loader import load_pdfs
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import FakeEmbeddings
from langchain_groq import ChatGroq


def ask_question(question):
    try:
        docs = load_pdfs()

        if not docs:
            return "No documents found."

        groq_api_key = os.getenv("GROQ_API_KEY")
        if not groq_api_key:
            return "GROQ_API_KEY not found. Check your .env file."

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )

        chunks = []
        for doc in docs:
            chunks.extend(splitter.split_text(doc))

        if not chunks:
            return "No text chunks created from the PDF."

        embeddings = FakeEmbeddings(size=1536)
        vectorstore = FAISS.from_texts(chunks, embeddings)

        results = vectorstore.similarity_search(question, k=3)

        if not results:
            return "No relevant results found."

        context = "\n\n".join([r.page_content for r in results])

        llm = ChatGroq(
            api_key=groq_api_key,
            model="llama-3.1-8b-instant"
        )

        prompt = f"""
You are an AI assistant.

Use the context to answer the question clearly.
Format the answer using bullet points when helpful.

Context:
{context}

Question:
{question}
"""

        response = llm.invoke(prompt)
        return response.content

    except Exception as e:
        return f"Error: {str(e)}"