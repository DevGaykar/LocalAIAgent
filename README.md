# 🧠 Local AI Q&A System using Ollama, LLaMA 3.2 & LangChain

## 📌 Overview

This project is a **local AI-powered question-answering system** that allows users to query structured data (CSV files) using natural language.

It uses a **Retrieval-Augmented Generation (RAG)** approach:

* CSV data → converted into embeddings → stored in a vector database
* User query → retrieves relevant data → LLM generates a contextual answer

All processing is done **locally (no API key required)** using Ollama.

---

## 🚀 Tech Stack

* **LLM:** LLaMA 3.2 (via Ollama)
* **Embeddings:** mxbai-embed-large
* **Framework:** LangChain
* **Vector Database:** ChromaDB
* **Backend:** Python

---

## ⚙️ How It Works

1. **Data Ingestion**

   * CSV files are loaded and processed
   * Data is split into chunks

2. **Embedding Generation**

   * Each chunk is converted into vector embeddings using `mxbai-embed-large`

3. **Vector Storage**

   * Embeddings are stored in **ChromaDB**

4. **User Query**

   * User asks a question in natural language

5. **Retrieval**

   * Relevant data is fetched from the vector database

6. **Answer Generation**

   * LLaMA 3.2 generates a final answer using retrieved context

---

## 🧩 Architecture

```
User Query
     ↓
Retriever (ChromaDB)
     ↓
Relevant Context
     ↓
LLaMA 3.2 (Ollama)
     ↓
Final Answer
```

---

## 🛠️ Setup Instructions

### 1. Install Ollama

Download and install Ollama from: https://ollama.com

### 2. Pull Required Models

```bash
ollama pull llama3.2:3b
ollama pull mxbai-embed-large
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python main.py
```

---

## 📂 Project Structure

```
├── main.py               # Main application logic
├── vector.py             # Retriver logic
├── realistic_restaurant_reviews.csv          # CSV files
├── chroma_db/            # Vector database (ignored in git)
├── requirements.txt
└── README.md
```

---

## 📊 Dataset

```
File: realistic_restaurant_reviews.csv
Description: Contains restaurant reviews used to test retrieval-based Q&A
Usage: The dataset is converted into embeddings and stored in ChromaDB for semantic search
```

---

## 💡 Key Features

* ✅ Fully local (no API cost)
* ✅ Works with custom CSV datasets
* ✅ Context-aware answers using RAG
* ✅ Scalable for larger datasets
* ✅ Privacy-friendly (no external calls)

---

## ⚠️ Notes

* `__pycache__/` and database files are excluded via `.gitignore`
* Ensure Ollama is running before executing the script

---

## 👨‍💻 Author

Dev Gaykar

---

## ⭐ If you found this useful

Give this repo a star and feel free to contribute!
