# 🚀 Applied AI/ML Engineering Assignment

A Retrieval-Augmented Generation (RAG) application built using **FastAPI**, **LangChain**, **ChromaDB**, **HuggingFace Embeddings**, and **Groq LLM**.

The application ingests PDF, HTML, and Markdown documents, stores semantic embeddings in ChromaDB, retrieves relevant context, and generates grounded answers with source citations.

---

# 📌 Features

- PDF, HTML, and Markdown document ingestion
- Automatic document chunking
- HuggingFace sentence embeddings
- ChromaDB vector database
- Semantic similarity search
- Groq LLM integration
- Source citations with page numbers
- Metadata filtering
- FastAPI REST API
- Interactive Swagger UI
- Retrieval evaluation
- Answer evaluation
- Position bias evaluation
- Verbosity bias evaluation
- A/B comparison
- Cost analysis
- Token usage & latency tracking

---

# 🛠 Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| FastAPI | REST API |
| LangChain | RAG Framework |
| ChromaDB | Vector Database |
| HuggingFace | Embeddings |
| Groq | Large Language Model |
| BeautifulSoup | HTML Parsing |
| PyMuPDF | PDF Parsing |

---

# 📁 Project Structure

```text
Applied-Ai/
│
├── app/
├── data/
├── docs/
│   └── screenshots/
├── evaluation/
├── ingestion/
├── logs/
├── scripts/
├── services/
├── tests/
├── vector_db/
│
├── README.md
├── requirements.txt
└── .env.example
```

---

# ⚙ Installation

Clone the repository

```bash
git clone <git clone https://github.com/khushi-1102/applied-ai-rag.git>
```

Move into the project

```bash
cd Applied-Ai
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file.

```env
GROQ_API_KEY=your_api_key
GROQ_MODEL=llama-3.3-70b-versatile
```

---

# 📥 Document Ingestion

```bash
python -m scripts.ingest
```

Example Output

```text
Loaded 4 documents
Created 14 chunks
Stored 14 chunks successfully in ChromaDB
```

---

# 🚀 Run the API

```bash
python -m uvicorn app.main:app --reload
```

Open Swagger UI

```
http://127.0.0.1:8000/docs
```

---

# 💬 Example Request

```json
{
  "question": "What are the requirements of the RAG application?",
  "source_type": "pdf"
}
```

---

# ✅ Example Response

```json
{
  "answer": "...",
  "sources": [
    "Gen_AI_assignment.pdf (Page 1)",
    "Gen_AI_assignment.pdf (Page 2)"
  ],
  "chunk_count": 3,
  "latency_ms": 2387
}
```

---

# 📊 Evaluation

Run the evaluation script

```bash
python -m scripts.evaluate
```

The project evaluates:

- Retrieval Quality
- Correctness
- Faithfulness
- Completeness
- Relevance

Evaluation results are saved in:

```text
evaluation/results.json
```

---

# ⚖️ Bias Evaluation

### Position Bias

```bash
python -m evaluation.position_bias
```

Evaluates whether the LLM judge changes its decision when the order of answers is swapped.

### Verbosity Bias

```bash
python -m evaluation.verbosity_bias
```

Evaluates whether longer answers receive unfairly higher scores.

### A/B Comparison

```bash
python -m evaluation.ab_compare
```

Compares two different answers or prompting strategies and selects the better one.

---

# 💰 Cost Analysis

Run:

```bash
python -m evaluation.cost_analysis
```

The project compares local **ChromaDB** with managed vector databases to demonstrate a cost-efficient RAG solution.

---

# 📸 Screenshots

## Project Structure

![Project Structure](docs/screenshots/project_structure.png)

---

## Swagger UI

![Swagger UI](docs/screenshots/swagger_ui.png)

---

## API Request

![API Request](docs/screenshots/api_request.png)

---

## API Response

![API Response](docs/screenshots/api_response.png)

---

# 🚀 Future Improvements

- Hybrid Search
- Cross-Encoder Re-ranking
- Docker Deployment
- Cloud Deployment
- Authentication
- Streaming Responses
- CI/CD Pipeline

---

# 👩‍💻 Author

**Khushi Sokriya**

B.Tech Computer Science & Engineering (Artificial Intelligence & Machine Learning)





