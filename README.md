# DocumentFlow 🚀

### From documents to searchable knowledge.

A modular, document-based Retrieval-Augmented Generation (RAG) application built with **Python, FastAPI, FastEmbed, ChromaDB and Google Gemini**.

DocumentFlow transforms PDF and DOCX documents into searchable knowledge, allowing users to ask natural-language questions and receive context-aware answers generated from their documents.

---

## ⚡ What is DocumentFlow?

DocumentFlow converts document content into searchable vector representations and uses semantic retrieval to find relevant information.

> 📄 Upload → Extract → Clean → Chunk → Embed → Store → Retrieve → Generate

Instead of manually searching through documents, users can ask questions in natural language and receive answers based on relevant document content.

### Why DocumentFlow?

Traditional keyword search looks for matching words, whereas semantic search looks for meaning.

For example:

| Document says | User asks |
|---|---|
| Annual compensation revision | When can an employee get a salary increase? |

These sentences use different words but express related concepts.

DocumentFlow converts document content and user questions into numerical embeddings, retrieves semantically related content, and passes the retrieved text to an LLM to generate an answer.

---

## 🏗️ System Architecture

The architecture illustrates the application layers, processing components, supporting technologies and storage.

<p align="center">
  <img src="docs/images/documentflow-architecture.png" alt="DocumentFlow RAG System Architecture" width="100%" />
</p>

## 🌿 Git Repository Diagram

The following diagram provides a visual representation of the DocumentFlow-RAG repository.

<p align="center">
  <img src="docs/images/shubhamktiwari2004-DocumentFlow-RAG-diagram.png" alt="DocumentFlow RAG Git Repository Diagram" width="100%" />
</p>

---

## 🔄 How Data Flows Through DocumentFlow

DocumentFlow follows two connected workflows: document ingestion and question answering.

### 1. Document Ingestion

```mermaid
flowchart TD
    A["PDF / DOCX"] --> B["Extract Document Content"]
    B --> C["Clean Extracted Text"]
    C --> D["Detect Sections"]
    D --> E["Create Section-Based Text Units"]
    E --> F["Tokenize and Chunk"]

    F --> G["Document Chunks"]
    G --> H["Generate BGE Embeddings"]
    H --> I["768-Dimensional Vectors"]
    I --> J["Store Chunks + Embeddings + Metadata"]
    J --> K[("ChromaDB")]

    style A fill:#2563eb,color:#fff
    style K fill:#15803d,color:#fff
```

### 2. Query and Answer Generation

```mermaid
flowchart TD
    A["User Question"] --> B["Query Validation"]
    B --> C["Generate Query Embedding"]
    C --> D["Semantic Similarity Search"]
    E[("ChromaDB")] --> D
    D --> F["Retrieve Relevant Chunks"]
    F --> G["Prepare Document Context"]
    G --> H["Google Gemini"]
    H --> I["Generated Answer"]

    style E fill:#15803d,color:#fff
    style I fill:#2563eb,color:#fff
```

### What gets stored in ChromaDB?

Each chunk is stored as an individual vector record.

| Component | Stored data |
|---|---|
| ID | Unique chunk ID |
| Document | Original chunk text |
| Embedding | 768-dimensional numerical vector |
| Metadata | Document ID, filename, chunk index and section information |

**Important:** Similarity distances are calculated during retrieval. They are not permanently stored as part of each vector record.

---

## 🧰 Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.11 | Core development |
| FastAPI | REST API |
| Pydantic | Data validation and schemas |
| PyMuPDF | PDF extraction |
| python-docx | DOCX extraction |
| tiktoken | Tokenization |
| FastEmbed | Embedding generation |
| BAAI/bge-base-en-v1.5 | Embedding model |
| ChromaDB | Vector database |
| Google Gemini | LLM-based answer generation |
| python-dotenv | Environment configuration |

---

## 🧠 Embedding and Retrieval

DocumentFlow uses **BAAI/bge-base-en-v1.5** through FastEmbed to generate semantic embeddings.

| Property | Value |
|---|---|
| Embedding model | BAAI/bge-base-en-v1.5 |
| Embedding dimensions | 768 |
| Execution | Local |
| Vector database | ChromaDB |
| Similarity metric | Cosine distance |

The same embedding model is used for document chunks and user questions, ensuring compatibility during similarity comparisons.

Lower cosine distance indicates greater similarity.

### Document-Specific and Global Search

DocumentFlow supports two retrieval modes:

- **Document-Specific Search:** Retrieves chunks belonging to a selected upload using its unique `document_id`.
- **Global Search:** Searches across uploaded documents when `document_id` is omitted.

Each upload receives a unique document ID, even when the same file is uploaded multiple times.

---

## 🤖 LLM Integration

Google Gemini generates natural-language answers using the retrieved document context.

The LLM receives:

- The user's original question.
- Relevant text chunks retrieved from ChromaDB.

The prompt instructs Gemini to:

1. Answer using the supplied document context.
2. Avoid inventing or assuming information.
3. Avoid relying on external knowledge.
4. Indicate when the answer is unavailable in the retrieved context.
5. Generate clear and relevant responses.

**Important:** Gemini receives the actual retrieved text chunks, not numerical embedding vectors.

---

## 📁 Project Structure

```text
DocumentFlow-RAG/
│
├── app/
│   ├── core/
│   │   └── config.py
│   │
│   ├── routes/
│   │   ├── upload.py
│   │   └── query.py
│   │
│   ├── services/
│   │   ├── file_service.py
│   │   ├── pdf_extractor.py
│   │   ├── docx_extractor.py
│   │   ├── text_extraction.py
│   │   ├── text_cleaner.py
│   │   ├── section_detector.py
│   │   ├── text_chunker.py
│   │   ├── embedding_service.py
│   │   ├── vector_store.py
│   │   └── llm_service.py
│   │
│   ├── schemas/
│   ├── utils/
│   │   └── tokenizer.py
│   │
│   └── main.py
│
├── docs/
│   ├── document-ingestion-pipeline/
│   ├── query-pipeline/
│   └── images/
│       ├── documentflow-architecture.png
│       └── shubhamktiwari2004-DocumentFlow-RAG-diagram.png
│
├── uploads/
│
├── .gitignore
├── requirement.txt
├── README.md
│
├── test_chunker.py
├── test_cleaner.py
├── test_delete_vectors.py
├── test_embedding.py
├── test_extraction.py
├── test_gemini.py
├── test_query_embedding.py
├── test_tokenizer.py
└── test_vector_search.py
```

*The structure illustrates the main application modules and repository files.*

---

## 📊 Implementation Status

| Component | Status |
|---|---|
| Document Upload | Complete |
| File Validation | Complete |
| PDF Extraction | Complete |
| DOCX Extraction | Complete |
| Text Cleaning | Complete |
| Section Detection | Complete |
| Section-Based Chunking | Complete |
| Embedding Generation | Complete |
| ChromaDB Integration | Complete |
| Vector Persistence | Complete |
| Query Embedding | Complete |
| Semantic Search | Complete |
| Document-Specific Retrieval | Complete |
| Global Document Retrieval | Complete |
| Context Preparation | Complete |
| Gemini Integration | Complete |
| LLM Answer Generation | Complete |

### Verified Embedding and Storage Example

```text
TOTAL CHUNKS:       2
TOTAL EMBEDDINGS:   2
VECTOR DIMENSIONS:  768
TOTAL RECORDS:      2

PERSISTENCE TEST:   SUCCESS
```

---

## 🧠 Understanding the RAG Pipeline

Document ingestion prepares the knowledge base. Retrieval and generation complete the RAG workflow.

```mermaid
flowchart TD
    subgraph INGESTION["DOCUMENT INGESTION"]
        A["PDF / DOCX"] --> B["Extract and Clean"]
        B --> C["Section-Based Chunking"]
        C --> D["Generate Embeddings"]
        D --> E[("ChromaDB")]
    end

    subgraph RETRIEVAL["RETRIEVAL"]
        F["User Query"] --> G["Query Embedding"]
        G --> H["Semantic Search"]
        E --> H
        H --> I["Relevant Chunks"]
    end

    subgraph GENERATION["GENERATION"]
        I --> J["Context Preparation"]
        J --> K["Google Gemini"]
        K --> L["Generated Answer"]
    end

    style E fill:#15803d,color:#fff
    style L fill:#2563eb,color:#fff
```

- **Ingestion:** Extracts, processes and stores document knowledge.
- **Retrieval:** Finds relevant information based on the user's question.
- **Generation:** Uses retrieved context to produce a natural-language answer.

---

## 🔌 API Endpoints

DocumentFlow exposes REST APIs through FastAPI.

| Method | Endpoint | Description |
|---|---|---|
| POST | `/upload` | Upload and process PDF or DOCX documents. |
| POST | `/query` | Retrieve relevant information and generate answers. |

### Document Upload

Upload a PDF or DOCX file using multipart form data.

The backend validates the file, extracts and processes its content, generates embeddings, and stores the resulting chunks in ChromaDB.

Each upload receives a unique document ID.

### Document Query

Submit a natural-language question to retrieve relevant information.

**Example request:**

```json
{
  "question": "What are the main technologies discussed in this document?",
  "document_id": "YOUR_DOCUMENT_UUID"
}
```

The `document_id` field is optional.

- When provided, retrieval is restricted to the specified document.
- When omitted, retrieval searches across uploaded documents.

**Example response:**

```json
{
  "question": "What are the main technologies discussed in this document?",
  "document_id": "YOUR_DOCUMENT_UUID",
  "answer": "The document discusses...",
  "total_results": 3,
  "results": [
    {
      "text": "Retrieved document content...",
      "metadata": {
        "document_id": "YOUR_DOCUMENT_UUID",
        "chunk_index": 0,
        "source_filename": "sample.pdf"
      },
      "distance": 0.25
    }
  ]
}
```

The response contains both the generated answer and retrieved chunks, allowing users to inspect the information used during answer generation.

---

## 🚀 Running the Project

### 1. Clone the repository

```bash
git clone https://github.com/shubhamktiwari2004/DocumentFlow-RAG.git
```

### 2. Navigate into the project

```bash
cd DocumentFlow-RAG
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirement.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/).

Keep your API key private. Never commit your `.env` file.

### 6. Start the FastAPI server

```bash
uvicorn app.main:app --reload
```

### 7. Open API documentation

Visit:

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

Use Swagger UI to upload documents and test the query endpoint.

---

## 📚 Detailed Documentation

The project documentation is organized into two main pipelines.

### Document Ingestion Pipeline

Covers upload, validation, extraction, cleaning, section-based chunking, embedding generation and vector storage.

### Query Pipeline

Covers query input, validation, query embedding, semantic retrieval and answer generation.

Refer to the `docs/` directory for the individual phase documentation.

---

## 🛣️ Future Enhancements

| Feature | Purpose |
|---|---|
| OCR | Support scanned documents and image-based PDFs |
| Reranking | Improve the relevance of retrieved chunks |
| Source Citations | Provide page-level references in generated answers |
| Conversation History | Support contextual follow-up questions |
| Frontend Interface | Provide a graphical document interaction experience |
| Document Management | Support document listing and deletion |
| Retrieval Optimization | Improve search quality and efficiency |

---

## ⚠️ Limitations

- Currently supports PDF and DOCX documents.
- Scanned documents requiring OCR are not supported.
- Answer quality depends on document extraction, chunking and retrieval relevance.
- Relevant information may be missed if semantic retrieval does not return the appropriate chunks.
- Gemini API availability, quotas and usage limits apply.

---

## 🎯 Project Goal

Build a document-based question-answering system that transforms uploaded documents into searchable knowledge and enables natural-language interaction through Retrieval-Augmented Generation.

**DocumentFlow — Turning documents into searchable knowledge.**

Built with Python 🐍
