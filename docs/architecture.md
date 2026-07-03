# System Architecture

```mermaid
flowchart LR

A[PDF / HTML / Markdown Documents]
-->B[Document Loader]

B-->C[Document Chunker]

C-->D[HuggingFace Embeddings]

D-->E[ChromaDB Vector Store]

User-->F[FastAPI API]

F-->G[Similarity Search]

G-->E

G-->H[Relevant Chunks]

H-->I[LLM (Groq)]

I-->J[Grounded Answer]

J-->K[Source Citations]

K-->User
```