# 📚 Conversational RAG Chatbot (FastAPI + Streamlit)

A production-style **Conversational Retrieval-Augmented Generation (RAG) system** that allows users to upload PDFs or URLs and interact with them using a chatbot interface.

This system supports **multi-turn conversations**, understands follow-up questions, and retrieves accurate answers using vector search.

---

## 🚀 Features

* 📄 Upload and process **PDF documents**
* 🌐 Load and query **web URLs**
* 🔍 Semantic search using **vector embeddings**
* 💬 Conversational chatbot with **memory**
* 🔁 Handles **follow-up questions** (e.g., "it", "that")
* ⚡ Fast backend using **FastAPI**
* 🎨 Interactive frontend using **Streamlit**
* 🧠 Context-aware retrieval using **LangChain**

---

## 🧠 Architecture

The system is built using a modular architecture:

1. **Document Ingestion**

   * PDF → PyMuPDF
   * Web → WebBaseLoader

2. **Processing**

   * Text splitting
   * Embedding generation (HuggingFace)

3. **Storage**

   * Vector database (ChromaDB)

4. **Retrieval**

   * History-aware retriever
   * Context-aware document fetching

5. **Generation**

   * LLM (Groq - LLaMA 3)
   * Answer generation with chat history

6. **Memory**

   * Session-based chat history

---

## 🏗️ Project Structure

```
RAGPROJECT/
│
├── backend/
│   ├── main.py
│   ├── rag_pipeline.py
│
├── frontend/
│   ├── app.py
│
├── .env
├── requirements.txt
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/nandidwaj/Conversational-RAG-Chatbot
cd rag-chatbot
```

---

### 2. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Setup environment variables

Create a `.env` file:

```
GROQ_API_KEY=your_api_key_here
```

---

## ▶️ Running the Application

### 🔹 Start Backend (FastAPI)

```bash
cd backend
uvicorn main:app --reload
```

Backend will run on:
👉 http://127.0.0.1:8000

---

### 🔹 Start Frontend (Streamlit)

```bash
cd frontend
streamlit run app.py
```

---

## 🧪 How to Use

1. Enter a **PDF path** or **URL**
2. Click **Load Data**
3. Ask questions like:

```
What is task decomposition?
How is it implemented?
Explain it simply
```

---

## 🧠 Key Concepts Used

* Retrieval-Augmented Generation (RAG)
* Vector Databases (ChromaDB)
* Embeddings (Sentence Transformers)
* Conversational Memory
* History-Aware Retrieval
* Prompt Engineering

---

## ⚠️ Limitations

* Depends on document quality
* Limited by model context window
* Retrieval may include extra details
* Requires internet for embeddings/LLM