
# EnterpriseAI

## Intelligent IT Support & Workflow Automation Agent

EnterpriseAI is an enterprise-focused AI application designed to
assist employees with IT troubleshooting, organization-specific
knowledge retrieval, intelligent support ticket management,
and automated enterprise workflows.

The project aims to combine Large Language Models (LLMs),
Retrieval-Augmented Generation (RAG), agentic workflows,
external tool integration, and knowledge graphs into a
full-stack AI-powered enterprise support platform.

## Project Status

**Under Active Development**

Current milestone: Document Loading and Chunking

Completed milestones: 4 of 15

Overall milestone progress: 26.7%

---

## Project Objectives

- Provide intelligent and context-aware IT support.
- Retrieve accurate information from enterprise documentation.
- Reduce hallucinations through knowledge-grounded responses.
- Automate support ticket creation and management.
- Execute multi-step workflows using AI agents.
- Integrate external tools through Model Context Protocol (MCP).
- Provide source citations for knowledge-based responses.
- Build a scalable, secure, and testable full-stack AI application.
- Evaluate AI response quality, latency, and operational cost.

---

## Implemented Features

### 1. Project Architecture and Configuration

- Modular Python application architecture.
- Python virtual environment and dependency management.
- Secure environment-based API configuration.
- Git-based version control.
- Feature branch and pull request workflow.
- Separation of application logic and configuration.

### 2. Large Language Model Integration

- LLM integration using the Groq Python SDK.
- GPT-OSS-120B model integration.
- Interactive command-line interface.
- User input validation.
- Configurable model parameters.
- Basic API exception handling.

### 3. Prompt Engineering and Conversation Memory

- Dedicated enterprise IT support system prompt.
- Context-aware multi-turn conversations.
- Short-term conversational memory.
- Sliding-window memory limited to 20 conversation messages.
- Conversation reset functionality.
- Structured IT troubleshooting responses.
- Security and operational constraints through system instructions.
- Modular separation of prompts, memory, and LLM logic.

### 4. Document Loading and Chunking

- Modular document ingestion pipeline.
- PDF, TXT, and DOCX document loading.
- Automatic identification of supported document formats.
- Document text extraction.
- Text cleaning and preprocessing.
- Document metadata preservation.
- Fixed-size character-based chunking.
- Recursive character-based chunking.
- Configurable chunk size and overlap.
- Unique chunk identifiers within the ingestion dataset.
- Synthetic enterprise IT knowledge base.
- Automated unit and integration testing.
- Document processing performance measurements.

---

## System Architecture

### Current Conversational AI Pipeline

    Employee
        |
        v
    Command-Line Interface
        |
        v
    Input Validation
        |
        v
    System Prompt + Conversation Memory
        |
        v
    Groq API - GPT-OSS-120B
        |
        v
    AI Response
        |
        v
    Conversation History Update

### Current Document Ingestion Pipeline

    Enterprise Documents (PDF, TXT, DOCX)
        |
        v
    Document Loading
        |
        v
    Text Extraction and Metadata
        |
        v
    Text Cleaning and Preprocessing
        |
        v
    Recursive Character Chunking
        |
        v
    Processed Chunks

The conversational AI and document ingestion pipelines currently
operate independently. They will be connected through embedding
generation, vector storage, and retrieval in upcoming milestones.

### Planned End-to-End Architecture

    React Frontend
        |
        v
    FastAPI Backend
        |
        v
    LangGraph Agent Orchestration
        |
        +---- RAG Knowledge Retrieval
        |         |
        |         +---- Embedding Model
        |         +---- ChromaDB
        |
        +---- Support Ticket Management
        |         |
        |         +---- PostgreSQL
        |
        +---- MCP Tool Integration
        |
        +---- RDF / SPARQL Knowledge Graph
        |
        v
    Large Language Model
        |
        v
    Context-Aware Response / Workflow Result

---

## Technology Stack

### Currently Implemented

| Technology | Purpose |
|------------|---------|
| Python 3.12 | Core application development |
| Groq SDK | LLM API integration |
| GPT-OSS-120B | Large Language Model |
| python-dotenv | Environment variable management |
| pypdf | PDF document processing |
| python-docx | Word document processing |
| LangChain Text Splitters | Recursive text chunking |
| pytest | Automated software testing |
| Git and GitHub | Version control and collaboration |

### Planned Technologies

| Technology | Purpose |
|------------|---------|
| Embedding Model | Text-to-vector conversion |
| ChromaDB | Vector database and similarity search |
| LangChain | RAG pipeline components |
| LangGraph | Agentic workflow orchestration |
| FastAPI | Python REST API backend |
| PostgreSQL | Persistent relational database |
| MCP | External tool integration |
| RDF and SPARQL | Knowledge graph integration |
| React | Frontend user interface |
| Docker | Application containerization |
| GitHub Actions | Continuous integration and deployment |

---

## Project Structure

    enterprise-ai-assistant/
    |
    |-- app/
    |   |-- __init__.py
    |   |-- config.py
    |   |-- main.py
    |   |-- llm.py
    |   |-- prompts.py
    |   |-- memory.py
    |   |
    |   |-- ingestion/
    |       |-- __init__.py
    |       |-- loader.py
    |       |-- preprocessor.py
    |       |-- chunker.py
    |       |-- pipeline.py
    |
    |-- data/
    |   |-- documents/
    |       |-- vpn_policy.txt
    |       |-- password_policy.txt
    |       |-- it_support_guide.txt
    |       |-- laptop_policy.pdf
    |       |-- employee_onboarding.docx
    |
    |-- tests/
    |   |-- test_loader.py
    |   |-- test_preprocessor.py
    |   |-- test_chunker.py
    |   |-- test_pipeline.py
    |
    |-- docs/
    |-- .env.example
    |-- .gitignore
    |-- requirements.txt
    |-- README.md

---

## Enterprise Knowledge Base

EnterpriseAI uses a synthetic enterprise knowledge base
representing a fictional organization named Nexora Technologies.

| Document | Format | Document ID |
|----------|--------|-------------|
| VPN Access Policy | TXT | NX-IT-001 |
| Password and Account Security Policy | TXT | NX-IT-002 |
| IT Service Desk Guide | TXT | NX-IT-003 |
| Laptop Replacement Policy | PDF | NX-IT-004 |
| Employee IT Onboarding Guide | DOCX | NX-IT-005 |

The knowledge base contains organization-specific policies,
security requirements, troubleshooting procedures, incident
priorities, escalation procedures, and employee IT guidelines.

These documents will be used to evaluate knowledge retrieval
and response grounding during RAG implementation.

---

## Document Ingestion

The document ingestion pipeline consists of four independent
components.

| Module | Responsibility |
|--------|----------------|
| loader.py | Load documents and extract text |
| preprocessor.py | Clean and normalize extracted text |
| chunker.py | Split text and preserve source metadata |
| pipeline.py | Coordinate the end-to-end ingestion process |

### Default Chunking Configuration

| Parameter | Value |
|-----------|-------|
| Chunk size | 1000 characters |
| Chunk overlap | 200 characters |
| Chunking strategy | Recursive character splitting |
| Supported formats | PDF, TXT, DOCX |

### Document Metadata

Each processed chunk preserves metadata such as:

- Source filename.
- File type.
- PDF page number, where applicable.
- Chunk identifier.
- Chunk index.
- Extracted text content.

Metadata will support source attribution, retrieval filtering,
debugging, and document traceability.

---

## Getting Started

### Prerequisites

- Python 3.12
- Git
- Groq API key
- Internet connection for LLM API access

### 1. Clone the Repository

Clone this repository using the GitHub Code button
and navigate to the project directory.

### 2. Create a Virtual Environment

```powershell
python -m venv .venv
```

### 3. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file using `.env.example` as a template.

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Linux or macOS:

```bash
cp .env.example .env
```

Configure the following environment variables:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

Never commit API keys or other sensitive credentials
to the repository.

### 6. Run the AI Assistant

```bash
python -m app.main
```

### 7. Run the Document Ingestion Pipeline

```bash
python -m app.ingestion.pipeline
```

### 8. Run Automated Tests

```bash
python -m pytest -v
```

For a concise test summary:

```bash
python -m pytest -q
```

---

## Assistant Commands

| Command | Description |
|---------|-------------|
| help | Display available commands |
| clear | Reset conversation history |
| exit | Close the application |
| quit | Close the application |

### IT Troubleshooting Response Structure

For IT troubleshooting questions, the assistant is instructed
to provide:

1. Problem description.
2. Possible causes.
3. Troubleshooting steps.
4. When to contact IT support.

General conversational questions are answered naturally
without forcing the troubleshooting format.

---

## Automated Testing

EnterpriseAI uses pytest for automated unit and integration
testing.

### Testing Scope

- TXT document loading.
- PDF loading and page metadata.
- DOCX document loading.
- Missing document handling.
- Unsupported file handling.
- Multiple document loading.
- Text cleaning and normalization.
- Empty document handling.
- Metadata preservation.
- Fixed-size character chunking.
- Recursive character chunking.
- Invalid chunk configurations.
- Empty and short text inputs.
- Unique chunk identifiers.
- End-to-end document ingestion.

### Testing Strategy

Automated tests are introduced after major feature
implementations to improve reliability and reduce regressions.

Temporary test documents are generated using pytest fixtures
without modifying the actual enterprise knowledge base.

Future testing will include:

- Mocked LLM API tests.
- Retrieval quality evaluation.
- REST API testing.
- Agent workflow testing.
- Security testing.
- End-to-end application testing.
- Continuous integration testing.

---

## Performance Benchmarking

Document ingestion performance is measured using Python's
high-resolution performance counter.

### Measured Metrics

- Number of source documents.
- Number of loaded records.
- Number of cleaned records.
- Number of generated chunks.
- Total chunk characters.
- Average chunk size.
- Document processing time.

### Chunking Configuration Comparison

| Chunk Size | Overlap | Generated Chunks | Processing Time (s) | Average Chunk Size |
|------------|---------|------------------|---------------------|--------------------|
Dataset: Five synthetic enterprise source documents.

| Chunk Size | Overlap | Generated Chunks | Processing Time (s) | Average Chunk Size |
|------------|---------|------------------|---------------------|--------------------|
|     500    |    50   |        20        |       0.0177        |       371.60       |
|    1000    |   200   |        10        |       0.0189        |       768.6        |
|    1500    |   300   |         8        |       0.0188        |       979.88       |

The default chunking configuration will be refined based on
retrieval quality, context preservation, processing latency,
and storage requirements.

Future performance evaluation will include:

- Embedding generation latency.
- Vector similarity search latency.
- Retrieval accuracy.
- LLM response latency.
- Token consumption.
- Estimated API cost.
- End-to-end response quality.

---

## Engineering Practices

EnterpriseAI follows an incremental software engineering
approach.

### Currently Implemented

- Modular application architecture.
- Separation of concerns.
- Environment-based configuration.
- Input validation.
- Basic exception handling.
- Feature branch development.
- Pull request workflow.
- Automated unit and integration testing.
- Performance measurements.
- Document metadata and traceability.
- Synthetic data privacy.

### Planned Engineering Improvements

- Token-based context budget management.
- API timeout and retry configuration.
- Structured application logging.
- Persistent conversation sessions.
- Bounded agent execution and stopping conditions.
- Evaluation datasets and quality metrics.
- Latency and cost optimization.
- Continuous integration and deployment.
- Production monitoring and observability.

---

## Security and Data Privacy

- API credentials are stored in environment variables.
- Sensitive configuration files are excluded from Git.
- All enterprise documents are fictional and created
  for demonstration purposes.
- No confidential company or client documentation is used.
- The assistant is instructed not to request passwords,
  API keys, or authentication codes.
- The assistant is instructed not to claim successful external
  actions unless the corresponding tools execute successfully.

Additional application-level security controls, authentication,
authorization, and prompt injection defenses will be implemented
in upcoming milestones.

---

## Current Limitations

- Conversation history is stored temporarily in memory.
- Conversation history is lost when the application terminates.
- Conversation memory is limited by message count rather
  than token count.
- Only a single local conversation session is supported.
- Scanned PDFs requiring OCR are not supported.
- DOCX extraction currently focuses on paragraph text.
- Document ingestion processes one directory level.
- Processed document chunks are stored temporarily in memory.
- Individual document processing failures are not yet isolated.
- Embeddings and vector database storage are not implemented.
- Document retrieval is not yet connected to the LLM.
- Chunk sizing is character-based rather than token-based.
- External tool execution is not implemented.
- Persistent database integration is not implemented.
- REST API and graphical frontend are not implemented.

---

## Development Roadmap

| Milestone | Description | Status |
|-----------|-------------|--------|
| 1 | Project Setup and Environment Configuration | Completed |
| 2 | LLM Integration | Completed |
| 3 | Prompt Engineering and Conversation Memory | Completed |
| 4 | Document Loading and Chunking | Completed |
| 5 | Embeddings and Vector Database Integration | Upcoming |
| 6 | Retrieval-Augmented Generation (RAG) | Planned |
| 7 | SQL and Support Ticket Management | Planned |
| 8 | FastAPI Backend Development | Planned |
| 9 | LangGraph Agentic Workflows | Planned |
| 10 | MCP Tool Integration | Planned |
| 11 | Knowledge Graph - RDF and SPARQL | Planned |
| 12 | React Frontend Development | Planned |
| 13 | Testing, Security and AI Evaluation | Planned |
| 14 | Docker, CI/CD and Cloud Deployment | Planned |
| 15 | Final Documentation and Project Demonstration | Planned |

---

## Upcoming Milestone

### Milestone 5 - Embeddings and Vector Database Integration

The next milestone will introduce:

- Text embeddings.
- Vector representations of enterprise documents.
- Semantic similarity.
- Embedding model integration.
- ChromaDB vector database.
- Persistent vector storage.
- Metadata-based filtering.
- Similarity search.
- Automated embedding and vector database tests.

This milestone will prepare the knowledge retrieval layer
required for Retrieval-Augmented Generation.

---

## Author

**Yash Sadalge**

Developed as an AI/ML engineering portfolio project focused
on enterprise AI applications, Generative AI, Retrieval-Augmented
Generation, agentic systems, backend engineering, and full-stack
AI development.
