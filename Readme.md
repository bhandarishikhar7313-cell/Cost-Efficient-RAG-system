# Cost-Efficient RAG Application

A Retrieval-Augmented Generation (RAG) system built using **ChromaDB**, **Sentence Transformers**, **FastAPI**, and **Google Gemini**. The project demonstrates how a low-cost local vector database can provide strong retrieval quality while avoiding the recurring costs of managed vector databases.

---

# Features

* Multi-format document ingestion

  * PDF
  * DOCX
  * TXT
  * Markdown

* Configurable chunking

  * Chunk size
  * Chunk overlap

* Semantic retrieval using embeddings

* Persistent vector storage using ChromaDB

* Metadata storage

  * Source file
  * Chunk ID
  * File hash

* Idempotent re-ingestion

  * Prevents duplicate vectors

* Grounded answer generation using Gemini

* Source citations with file names and chunk IDs

* REST API support using FastAPI

* Retrieval evaluation pipeline

---

# Architecture

![Cost-Efficient RAG Architecture](Architecture.png)

---

# System Workflow

## 1. Document Ingestion Pipeline

The ingestion pipeline processes documents and stores embeddings in ChromaDB.

### Supported Formats

* PDF
* DOCX
* TXT
* Markdown

### Flow

```text
Documents
    ↓
Text Extraction
    ↓
Chunking
    ↓
Embedding Generation
    ↓
ChromaDB Storage
```

### Metadata Stored

```text
source
chunk_id
file_hash
```

### Duplicate Prevention

Every file is hashed before ingestion.

If the hash already exists:

```text
Document skipped
```

This ensures idempotent re-ingestion and avoids duplicate vectors.

---

## 2. Query (RAG) Pipeline

The online query pipeline retrieves relevant chunks and generates grounded answers.

### Flow

```text
User Question
      ↓
Query Embedding
      ↓
Top-K Retrieval
      ↓
Retrieved Chunks
      ↓
Gemini
      ↓
Answer + Citations
```

### Grounding Strategy

The LLM is instructed to:

* Use only retrieved context
* Avoid hallucinations
* Return a fallback response when information is unavailable

Example:

```text
I could not find the answer in the provided documents.
```

---

# Tech Stack

| Component       | Technology                |
| --------------- | ------------------------- |
| Backend         | Python                    |
| API             | FastAPI                   |
| Vector Store    | ChromaDB                  |
| Embedding Model | all-MiniLM-L6-v2          |
| LLM             | Gemini 2.5 Flash lite     |
| Chunking        | LangChain                 |
| Server          | Uvicorn                   |
| Evaluation      | Custom Evaluation Harness |

---

# Component Responsibilities

## loaders.py

Responsible for:

* PDF extraction
* DOCX extraction
* TXT loading
* Markdown loading

---

## ingest.py

Responsible for:

* Chunk generation
* Embedding creation
* Metadata creation
* ChromaDB insertion
* Duplicate detection using file hashes

---

## retrieve.py

Responsible for:

* Query embedding
* Top-K retrieval
* Similarity search

Returns:

* Retrieved chunks
* Metadata
* Distances

---

## rag.py

Responsible for:

* Building context
* Prompt creation
* Gemini interaction
* Grounded answer generation
* Source citation generation

---

## app.py

Provides REST APIs:

### Upload Endpoint

```http
POST /upload
```

Uploads and ingests new documents.

### Query Endpoint

```http
POST /query
```

Returns:

* Answer
* Sources
* Chunk citations

---

## evaluation.py

Responsible for:

* Recall@K
* Precision@K
* Hit Rate
* MRR
* nDCG
* Latency metrics

Generates:

```text
evaluation_results.csv
failed_questions.csv
```

---

# Installation

## Clone Repository

```bash
git clone <"repo">
cd Cost_efficient_RAG_Application
```

## Create Virtual Environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

# Running the Project

## Ingest Documents

```bash
python -m src.ingest
```

---

## Run CLI RAG

```bash
python -m src.rag
```

---

## Run FastAPI Server

```bash
uvicorn src.app:app --reload
```

Server:

```text
http://127.0.0.1:8000
```

---

# Example Query

Question:

```text
How much maternity leave do employees receive?
```

Answer:

```text
Employees receive 26 weeks maternity leave.
```

Sources:

```text
hr_policy.txt (Chunk 0)
Employee-Handbook.pdf (Chunk 12)
```

---

# Retrieval Evaluation

Evaluation was performed using a fixed benchmark set of questions.

## Results

| Metric             | Score   |
| ------------------ | ------- |
| Recall@3           | 0.838   |
| Precision@3        | 0.249   |
| Hit Rate           | 0.838   |
| MRR@3              | 0.715   |
| Retrieval Accuracy | 0.838   |
| nDCG@3             | 0.60    |
| Average Latency    | 16.5 ms |
| P50 Latency        | 16.1 ms |
| P95 Latency        | 20.5 ms |

---

# Cost Analysis

The primary objective was to evaluate whether a local vector database can provide acceptable retrieval quality at significantly lower cost than managed vector stores.

## Estimated Monthly Cost

| Dataset Size | ChromaDB     | Managed Vector DB         |
| ------------ | ------------ | ------------------------- |
| 100K vectors | ~$0          | ~$20/month                |
| 1M vectors   | ~$0          | ~$70/month                |
| 10M vectors  | ~$5–10/month | Hundreds of dollars/month |

---

# Discussion

## Retrieval vs Generation

The primary bottleneck observed was retrieval quality rather than answer generation.

When relevant chunks were successfully retrieved, Gemini generally produced accurate grounded answers.

---

## When to Use ChromaDB

ChromaDB is suitable when:

* Cost is a major concern
* Dataset size is moderate
* Self-hosting is acceptable
* Low operational complexity is desired

---

## When to Use a Managed Vector Database

Managed solutions become preferable when:

* High availability is required
* Multi-region deployment is needed
* Query traffic becomes very large
* Vector count reaches tens of millions
* Operational overhead becomes significant

---

# Conclusion

This project demonstrates that a ChromaDB-based RAG system can achieve strong retrieval performance while eliminating recurring vector database costs.

Final results:

```text
Recall@3 = 83.8%
MRR@3 = 71.5%
Average Retrieval Latency = 16.5 ms
```

The system provides a practical and cost-efficient alternative to managed vector databases for small-to-medium RAG deployments.
