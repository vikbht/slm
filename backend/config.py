import os

class Config:
    # Model Configuration
    MODEL_REPO = "microsoft/Phi-3-mini-4k-instruct-gguf"
    MODEL_FILENAME = "Phi-3-mini-4k-instruct-q4.gguf"
    MODELS_DIR = "./models"
    MODEL_PATH = os.path.join(MODELS_DIR, MODEL_FILENAME)
    
    # Prompt Template Type (phi3, chatml, llama2, etc.)
    PROMPT_TEMPLATE = "phi3"
    
    # RAG Configuration
    CHROMA_DB_DIR = "./data/chroma_db"
    EMBEDDING_MODEL = "all-MiniLM-L6-v2"
