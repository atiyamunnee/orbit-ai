
# 🪐 Orbit AI

An AI-powered educational assistant that uses Retrieval-Augmented
Generation (RAG) to answer questions about the solar system using
NASA reference documents.

Built with Microsoft Azure, Python, and Streamlit, Orbit AI combines
hybrid search, vector embeddings, semantic reranking, and large
language models to generate contextually grounded responses with
traceable source citations.

## Features

- Cloud-based document ingestion and indexing
- Automated document chunking and vectorization
- Hybrid keyword and vector search
- Semantic reranking for improved retrieval relevance
- Context-grounded response generation
- Numbered source citations and supporting document excerpts
- Prompt-based hallucination mitigation
- Interactive conversational interface
- Modular Python backend

## System Architecture

```mermaid
flowchart TD
    A[NASA Reference Documents] --> B[Azure Blob Storage]
    B --> C[Azure AI Search Indexer]
    C --> D[Document Chunking]
    D --> E[Azure OpenAI Embedding Model]
    E --> F[Azure AI Search Vector Index]

    G[Streamlit User Interface] --> H[Python Retrieval Layer]
    H --> I[Hybrid Search]
    F --> I
    I --> J[Semantic Reranking]
    J --> K[Top 5 Document Chunks]
    K --> L[Context Assembly]
    L --> M[GPT-4.1-mini]
    M --> N[Grounded Response and Citations]
    N --> G
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application and backend development |
| Azure Blob Storage | Document storage |
| Azure AI Foundry | AI model deployment |
| Azure AI Search | Hybrid retrieval and vector indexing |
| GPT-4.1-mini | Response generation |
| text-embedding-3-small | Vector embeddings |
| HNSW | Approximate nearest-neighbor search |
| Semantic Ranker | Contextual relevance ranking |
| Streamlit | Interactive frontend |
| Git | Version control |

## Retrieval Pipeline

Orbit AI implements a hybrid retrieval strategy that combines
traditional keyword search with vector similarity search.

1. The user submits a natural-language question.
2. Azure AI Search vectorizes the query using the deployed
   embedding model.
3. Keyword and vector searches retrieve candidate document chunks.
4. Reciprocal Rank Fusion combines the search rankings.
5. Semantic reranking evaluates contextual relevance.
6. The five highest-ranked chunks are passed to the generation layer.

The vector search configuration uses:

- Embedding dimensions: 1536
- Similarity metric: Cosine
- Vector indexing algorithm: HNSW
- Vector candidate count: 50
- Final retrieval count: 5

## Generation Pipeline

Retrieved document chunks are assembled into a structured context
and passed to GPT-4.1-mini alongside the user's question.

The system prompt instructs the model to:

- Generate answers using retrieved evidence.
- Cite supporting document chunks.
- Acknowledge insufficient information.
- Avoid fabricated facts and citations.
- Restrict responses to the application's knowledge domain.
- Treat retrieved content as reference data rather than instructions.

These measures are designed to reduce hallucinations and improve
response transparency.

## Project Structure

```text
orbit-ai/
├── app.py              # Streamlit interface
├── retrieval.py        # Hybrid retrieval and semantic ranking
├── generation.py       # LLM integration and context assembly
├── requirements.txt    # Python dependencies
├── .env.example        # Environment configuration template
├── .gitignore          # Git exclusions
└── README.md           # Project documentation
```

## Getting Started

### Prerequisites

- Python 3.10+
- Azure subscription
- Azure AI Search service
- Azure Blob Storage
- Azure OpenAI model deployments
- Configured search index with integrated vectorization

### Installation

Clone the repository and navigate to the project directory.

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create an environment configuration file:

```bash
cp .env.example .env
```

Configure the following environment variables:

```env
AZURE_SEARCH_ENDPOINT=
AZURE_SEARCH_API_KEY=
AZURE_SEARCH_INDEX_NAME=
AZURE_SEARCH_SEMANTIC_CONFIG=

AZURE_OPENAI_ENDPOINT=
AZURE_OPENAI_API_KEY=
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-4.1-mini
AZURE_OPENAI_EMBEDDING_DEPLOYMENT=text-embedding-3-small
AZURE_OPENAI_API_VERSION=2024-10-21

TOP_K=5
```

### Run the Application

```bash
streamlit run app.py
```

Navigate to `http://localhost:8501`.

### Test Individual Components

Test document retrieval:

```bash
python retrieval.py
```

Test end-to-end response generation:

```bash
python generation.py
```

## Engineering Decisions

### Integrated Vectorization

Azure AI Search handles document and query vectorization,
reducing the need for a separate embedding pipeline within
the application backend.

### Hybrid Retrieval

Combining lexical and vector search enables retrieval based
on both exact terminology and semantic similarity.

### Semantic Reranking

Semantic reranking improves the ordering of retrieved chunks
before they are passed to the language model.

### Modular Architecture

Retrieval, generation, and presentation are separated into
independent components to support maintainability, testing,
and future extensions.

### Security

Credentials are managed through environment variables and
excluded from version control. The retrieval layer uses a
search query key rather than an administrative key.

## Knowledge Source

NASA Solar System Lithograph Set.

The application retrieves information from indexed NASA reference
material rather than relying exclusively on the language model's
pretrained knowledge.

## Current Limitations

- Knowledge coverage is limited to indexed reference documents.
- Follow-up questions do not currently use conversation history
  during retrieval or generation.
- Source citations reference document chunks rather than exact
  PDF page numbers.
- Formal retrieval and generation evaluation is pending.
- Prompt-based grounding does not guarantee factual accuracy.

## Future Enhancements

- Conversational query rewriting
- Automated RAG evaluation
- Retrieval precision and recall benchmarking
- Citation verification
- Token usage and inference cost monitoring
- Application telemetry and observability
- Managed identity authentication
- Multimodal document retrieval
- CI/CD deployment

## Author

Atiya Munnee

Developed as an applied AI engineering portfolio project
demonstrating cloud-based retrieval architecture, enterprise
search, LLM integration, and AI application development.
