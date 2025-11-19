workspace "Offline SLM RAG App" "Architecture for the Offline SLM RAG Application" {

    model {
        user = person "User" "A user who wants to chat with their documents offline."

        slmApp = softwareSystem "Offline SLM RAG App" "Allows users to ingest documents and chat with them using a local SLM." {
            
            frontend = container "Frontend" "Provides the chat UI and document upload." "Streamlit (Python)" "Web Browser"
            
            backend = container "Backend API" "Handles business logic, RAG, and LLM inference." "FastAPI (Python)" {
                apiHandler = component "API Handler" "Exposes /ingest and /chat endpoints." "FastAPI"
                ragEngine = component "RAG Engine" "Handles document parsing, chunking, and embedding." "rag.py"
                slmWrapper = component "SLM Wrapper" "Manages model loading and prompt formatting." "llm.py"
                config = component "Config" "Centralized configuration." "config.py"
            }
            
            chroma = container "Vector Database" "Stores document embeddings for retrieval." "ChromaDB (File-based)" "Database"
            llm = container "SLM Model" "Runs the quantized language model locally." "Llama-cpp-python (GGUF)" "Model"
        }

        # Relationships
        user -> frontend "Uses" "HTTP"
        frontend -> apiHandler "Calls API" "JSON/HTTP"
        
        apiHandler -> ragEngine "Uses for ingestion & search"
        apiHandler -> slmWrapper "Uses for generation"
        
        ragEngine -> chroma "Persists embeddings to" "In-process API"
        ragEngine -> config "Reads settings"
        
        slmWrapper -> llm "Infers" "In-process API"
        slmWrapper -> config "Reads settings"
    }

    views {
        systemContext slmApp "SystemContext" {
            include *
            autoLayout
        }

        container slmApp "Containers" {
            include *
            autoLayout
        }

        component backend "Components" {
            include *
            autoLayout
        }

        styles {
            element "Software System" {
                background #1168bd
                color #ffffff
            }
            element "Person" {
                shape Person
                background #08427b
                color #ffffff
            }
            element "Container" {
                background #438dd5
                color #ffffff
            }
            element "Component" {
                background #85bbf0
                color #000000
            }
            element "Database" {
                shape Cylinder
            }
            element "Web Browser" {
                shape WebBrowser
            }
        }
    }
}
