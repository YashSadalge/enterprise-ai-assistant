# EnterpriseAI

## Intelligent IT Support & Workflow Automation Agent

EnterpriseAI is an agentic AI application designed to assist
employees with IT support, enterprise knowledge retrieval,
and support ticket management.

## Project Status

Under active development.

## Implemented Features

- Modular Python application architecture
- Secure environment-based configuration
- LLM integration using the Groq Python SDK
- Interactive command-line interface
- Basic system prompt for IT support
- User input validation

## Running Locally

1. Create and activate a Python virtual environment.
2. Install dependencies using:
   `python -m pip install -r requirements.txt`
3. Create a `.env` file using `.env.example` as a template.
4. Configure a valid Groq API key and supported model ID.
5. Run the application using:
   `python -m app.main`

## Current Limitations

- No conversation history
- No enterprise document retrieval
- No external tool execution
- No database integration
- API error handling is not yet implemented

## Planned Features

- LLM-powered IT support assistant
- Retrieval-Augmented Generation (RAG)
- Enterprise document search
- Agentic workflows using LangGraph
- MCP-based tool integration
- Support ticket management
- REST API integration
- Knowledge graph integration
- Automated testing
- Docker deployment and CI/CD

## Planned Technology Stack

Python, LangGraph, FastAPI, ChromaDB, PostgreSQL,
MCP, Streamlit, Pytest, Docker and GitHub Actions.


---

## Milestone 3 - Prompt Engineering and Conversation Memory

### Implemented Features

- Context-aware AI conversations using GPT-OSS-120B through the Groq API.
- Dedicated system prompt for enterprise IT support.
- Short-term conversational memory using Python lists and dictionaries.
- Sliding-window memory limited to 20 conversation messages.
- Conversation reset functionality.
- Structured troubleshooting responses.
- Basic API exception handling.
- Modular separation of configuration, prompts, memory and LLM logic.

### Available Commands

| Command | Description |
|---------|-------------|
| `help` | Display available commands |
| `clear` | Reset conversation history |
| `exit` | Close the application |
| `quit` | Close the application |

### Response Structure

For IT troubleshooting queries, the assistant provides:

1. Problem description
2. Possible causes
3. Troubleshooting steps
4. When to contact IT support

### Technical Implementation

- `config.py`: Environment variables and model configuration.
- `prompts.py`: System instructions and response guidelines.
- `memory.py`: Conversation history and sliding-window memory.
- `llm.py`: LLM communication and context-aware response generation.
- `main.py`: Interactive command-line interface and exception handling.

### Current Limitations

- Conversation history is lost when the application terminates.
- History is limited by message count rather than token count.
- The application supports a single local conversation session.
- Responses are not yet grounded in enterprise documentation.
- External tools and ticket management are not yet integrated.
- No persistent database or graphical user interface.

### Upcoming Milestone

Milestone 4 - Document Loading and Chunking

This milestone will establish the foundation for Retrieval-Augmented Generation (RAG).


## Author

Yash Sadalge
