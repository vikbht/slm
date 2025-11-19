# Architecture - C4 Model

This document describes the architecture of the Offline SLM RAG application.

## Structurizr DSL
The architecture is defined using the Structurizr DSL in [workspace.dsl](workspace.dsl).

You can visualize this using [Structurizr Lite](https://structurizr.com/help/lite) or the [Structurizr CLI](https://structurizr.com/help/cli).

### Quick View (Mermaid)
Below are the Mermaid diagrams generated from the same model concept for quick reference.

Shows the software system in the context of the people and other systems it interacts with.

```mermaid
C4Context
    title System Context Diagram for Offline SLM RAG App

    Person(user, "User", "A user who wants to chat with their documents offline.")
    System(slm_app, "Offline SLM RAG App", "Allows users to ingest documents and chat with them using a local SLM.")
    
    Rel(user, slm_app, "Uses", "Web Interface")
```

## Level 2: Container Diagram

Shows the high-level containers (applications, data stores) that make up the software system.

```mermaid
C4Container
    title Container Diagram for Offline SLM RAG App

    Person(user, "User", "Interacts with the chat interface.")

    Container_Boundary(c1, "Offline SLM RAG App") {
        Container(frontend, "Frontend", "Streamlit (Python)", "Provides the chat UI and document upload.")
        Container(backend, "Backend API", "FastAPI (Python)", "Handles business logic, RAG, and LLM inference.")
        ContainerDb(chroma, "Vector Database", "ChromaDB (File-based)", "Stores document embeddings for retrieval.")
        Container(llm, "SLM Model", "Llama-cpp-python (GGUF)", "Runs the quantized language model locally.")
    }

    Rel(user, frontend, "Visits", "HTTP")
    Rel(frontend, backend, "Calls API", "JSON/HTTP")
    Rel(backend, chroma, "Reads/Writes", "In-process API")
    Rel(backend, llm, "Infers", "In-process API")
```

## Level 3: Component Diagram (Backend)

Shows the components inside the Backend API container.

```mermaid
C4Component
    title Component Diagram for Backend API

    Container(frontend, "Frontend", "Streamlit", "Web Interface")

    Container_Boundary(backend_api, "Backend API") {
        Component(api_handler, "API Handler", "FastAPI", "Exposes /ingest and /chat endpoints.")
        Component(rag_engine, "RAG Engine", "rag.py", "Handles document parsing, chunking, and embedding.")
        Component(llm_wrapper, "SLM Wrapper", "llm.py", "Manages model loading and prompt formatting.")
        Component(config, "Config", "config.py", "Centralized configuration.")
    }

    ContainerDb(chroma, "Vector DB", "ChromaDB", "Storage")
    Container(model_file, "Model File", "GGUF", "Local File")

    Rel(frontend, api_handler, "Makes requests to")
    Rel(api_handler, rag_engine, "Uses for ingestion & search")
    Rel(api_handler, llm_wrapper, "Uses for generation")
    Rel(rag_engine, chroma, "Persists embeddings to")
    Rel(llm_wrapper, model_file, "Loads")
    Rel(llm_wrapper, config, "Reads settings")
    Rel(rag_engine, config, "Reads settings")
```
