# DocumentFlow 🚀

### From documents to searchable knowledge.

A modular, document-based Retrieval-Augmented Generation (RAG) application built with **Python, FastAPI, FastEmbed, ChromaDB and Google Gemini**.

DocumentFlow transforms ordinary PDF and DOCX documents into searchable knowledge, allowing users to ask natural-language questions and receive context-aware answers generated from their documents.

---

## ⚡ What is DocumentFlow?

DocumentFlow transforms documents into **searchable vector representations** and uses semantic retrieval to find relevant information.

\<blockquote>
📄 Upload → Extract → Clean → Chunk → Embed → Store → Retrieve → Generate
\</blockquote>

Instead of manually searching through pages, users can ask questions in natural language and receive answers based on relevant document content.



\<details>
\<summary>\<strong>💡 Why are we building this?\</strong>\</summary>

Traditional keyword search looks for matching words.

Semantic search looks for meaning.

For example:

| Document says                | User asks                                   |
| ---------------------------- | ------------------------------------------- |
| Annual compensation revision | When can an employee get a salary increase? |

These sentences use different words but express related concepts.

DocumentFlow converts document content and user questions into numerical embeddings, allowing the application to retrieve semantically related information.

The retrieved content is then passed to an LLM to generate a meaningful answer.

\</details>

---

## 🏗️ System Architecture

The architecture of DocumentFlow, showing its application layers, processing components, supporting technologies and storage.

<p align="center">
  <img
    src="docs/images/documentflow-architecture.png"
    alt="DocumentFlow RAG System Architecture"
    width="100%"
  />
</p>

## 🌿 Git Repository Diagram

The Git diagram provides a visual representation of the DocumentFlow-RAG repository and its development structure.

<p align="center">
  <img
    src="docs/images/shubhamktiwari2004-DocumentFlow-RAG-diagram.png"
    alt="DocumentFlow RAG Git Repository Diagram"
    width="100%"
  />
</p>

## 🔄 How Data Flows Through DocumentFlow

DocumentFlow follows two connected workflows: document ingestion and question answering.

### 1. Document Ingestion

Let's follow one document through the processing stages.

```mermaid
flowchart TD
    A["📄 sample.pdf"] --> B["Extract page text"]
    B --> C["Clean extracted text"]
    C --> D["Detect sections and create text units"]
    D --> E["Tokenize and split"]

    E --> F["Chunk 1"]
    E --> G["Chunk 2"]

    F --> H["BGE Embedding"]
    G --> I["BGE Embedding"]

    H --> J["768-dimensional vector"]
    I --> K["768-dimensional vector"]

    J --> L["Store chunk + vector + metadata"]
    K --> M["Store chunk + vector + metadata"]

    L --> N[("ChromaDB")]
    M --> N

    style A fill:#2563eb,color:#fff
    style N fill:#15803d,color:#fff
```

### 2. Query and Answer Generation

Once documents are stored, users can ask questions about their contents.

```mermaid
flowchart TD
    A["User Question"] --> B["Generate Query Embedding"]
    B --> C["Semantic Similarity Search"]
    D[("ChromaDB")] --> C
    C --> E["Retrieve Relevant Chunks"]
    E --> F["Prepare Document Context"]
    F --> G["Google Gemini"]
    G --> H["Generated Answer"]

    style D fill:#15803d,color:#fff
    style H fill:#2563eb,color:#fff
```

### What exactly gets stored?

Each chunk becomes an individual record in ChromaDB.

| Component | Stored data                                              |
| --------- | -------------------------------------------------------- |
| ID        | Unique chunk ID                                          |
| Document  | Actual chunk text                                        |
| Embedding | 768 numerical values                                     |
| Metadata  | Document ID, filename, chunk index and source references |

Example of the logical structure:

```text
DocumentChunk
│
├── Chunk 1
│   ├── Chunk ID
│   ├── Text
│   ├── Embedding [768 dimensions]
│   └── Metadata
│
└── Chunk 2
    ├── Chunk ID
    ├── Text
    ├── Embedding [768 dimensions]
    └── Metadata
```

**Important:** Similarity distances are calculated during retrieval. They are not permanently stored as part of each vector record.

---

## 🧰 Tech Stack

| Technology            | Purpose                     |
| --------------------- | --------------------------- |
| Python 3.11           | Core development            |
| FastAPI               | REST API                    |
| Pydantic              | Data validation and schemas |
| PyMuPDF               | PDF extraction              |
| python-docx           | DOCX extraction             |
| tiktoken              | Tokenization                |
| FastEmbed             | Embedding generation        |
| BAAI/bge-base-en-v1.5 | Embedding model             |
| ChromaDB              | Vector database             |
| Google Gemini         | LLM-based answer generation |
| python-dotenv         | Environment configuration   |

---

## 🧠 Embedding and Retrieval

DocumentFlow uses **BAAI/bge-base-en-v1.5** through FastEmbed to generate semantic embeddings.

| Property             | Value                 |
| -------------------- | --------------------- |
| Embedding model      | BAAI/bge-base-en-v1.5 |
| Embedding dimensions | 768                   |
| Execution            | Local                 |
| Vector database      | ChromaDB              |
| Similarity metric    | Cosine distance       |

Each document chunk is converted into a 768-dimensional vector.

When a user submits a question, the same embedding model generates a query vector. ChromaDB compares it against stored vectors and retrieves the most relevant chunks.

Lower cosine distance indicates greater similarity.

### Document-Specific and Global Search

DocumentFlow supports two retrieval modes:

- **Document-Specific Search:** Retrieves chunks belonging to a particular document using its unique document ID.
- **Global Search:** Searches across all uploaded documents when no document ID is provided.

This allows users to ask questions about one particular document or search across the entire document collection.

---

## 🤖 LLM Integration

Google Gemini is integrated to generate natural-language answers using retrieved document context.

The LLM receives:

- The user's question.
- Relevant text chunks retrieved from ChromaDB.

The prompt instructs Gemini to:

1. Answer using only the supplied document context.
2. Avoid inventing or assuming information.
3. Avoid relying on external knowledge.
4. Clearly indicate when the answer is unavailable in the retrieved context.
5. Generate clear and relevant responses.

**Important:** Embeddings are used for semantic retrieval. Gemini receives the actual retrieved text chunks, not numerical embedding vectors.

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
│   │
│   ├── utils/
│   │   └── tokenizer.py
│   │
│   └── main.py
│
├── docs/
│   └── images/
│       ├── shubhamktiwari2004-document-ingestion-pipeline-diagram.png
│       └── DocumentFlow Architecture Infographic.png
│
├── uploads/
├── chroma_db/
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

*The structure above illustrates the main application modules.*

---

## 📊 Implementation Status

\<details open>
\<summary>\<strong>✅ Completed implementation\</strong>\</summary>

| Stage                       | Status     |
| --------------------------- | ---------- |
| Document Upload             | ✅ Complete |
| File Validation             | ✅ Complete |
| PDF Extraction              | ✅ Complete |
| DOCX Extraction             | ✅ Complete |
| Text Cleaning               | ✅ Complete |
| Section Detection           | ✅ Complete |
| Text Chunking               | ✅ Complete |
| Embedding Generation        | ✅ Complete |
| ChromaDB Integration        | ✅ Complete |
| Vector Persistence          | ✅ Complete |
| Query Embedding             | ✅ Complete |
| Semantic Search             | ✅ Complete |
| Document-Specific Retrieval | ✅ Complete |
| Global Document Retrieval   | ✅ Complete |
| Context Preparation         | ✅ Complete |
| Gemini Integration          | ✅ Complete |
| LLM Answer Generation       | ✅ Complete |

\</details>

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

**Document ingestion is the preparation stage of RAG. Retrieval and generation complete the workflow.**

```mermaid
flowchart TD
    subgraph INGESTION["DOCUMENT INGESTION"]
        A["PDF / DOCX"] --> B["Extract and Clean"]
        B --> C["Chunk and Embed"]
        C --> D[("ChromaDB")]
    end

    subgraph RETRIEVAL["RETRIEVAL"]
        E["User Query"] --> F["Query Embedding"]
        F --> G["Semantic Search"]
        D --> G
        G --> H["Relevant Chunks"]
    end

    subgraph GENERATION["GENERATION"]
        H --> I["Context Preparation"]
        I --> J["Google Gemini"]
        J --> K["Generated Answer"]
    end

    style D fill:#15803d,color:#fff
    style K fill:#2563eb,color:#fff
```

- **Ingestion:** Extracts, processes and stores document knowledge.
- **Retrieval:** Finds relevant information based on the user's question.
- **Generation:** Uses retrieved context to produce a natural-language answer.

Together, these stages form the Retrieval-Augmented Generation workflow.

---

## 🔌 API Endpoints

DocumentFlow exposes REST APIs through FastAPI.

| Method | Endpoint  | Description                                         |
| ------ | --------- | --------------------------------------------------- |
| POST   | `/upload` | Upload and process PDF or DOCX documents.           |
| POST   | `/query`  | Retrieve relevant information and generate answers. |

### Document Upload

Upload a PDF or DOCX file using multipart form data.

The backend validates the file, extracts and processes its content, generates embeddings, and stores the resulting chunks in ChromaDB.

Each upload receives a unique document ID.

### Document Query

Submit a natural-language question to retrieve relevant information.

Example request:

```json
{
  "question": "What are the main technologies discussed in this document?",
  "document_id": "YOUR_DOCUMENT_UUID"
}
```

The `document_id` field is optional.

- When provided, retrieval is restricted to the specified document.
- When omitted, retrieval searches across all uploaded documents.

Example response:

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

The response contains both the generated answer and the retrieved chunks, allowing users to inspect the information used during answer generation.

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
pip install -r requirements.txt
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

DocumentFlow is organized into modular components, each responsible for a specific stage of the RAG workflow.

The `app/` directory separates API routes, services, schemas, configuration and utilities.

---

## 🛣️ Future Enhancements

Potential improvements include:

| Feature                | Purpose                                             |
| ---------------------- | --------------------------------------------------- |
| OCR                    | Support scanned documents and image-based PDFs      |
| Advanced Chunking      | Improve structure-aware text segmentation           |
| Reranking              | Improve the relevance of retrieved chunks           |
| Source Citations       | Provide page-level references in generated answers  |
| Conversation History   | Support contextual follow-up questions              |
| Frontend Interface     | Provide a graphical document interaction experience |
| Document Management    | Support document listing and deletion               |
| Retrieval Optimization | Improve search quality and retrieval efficiency     |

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
