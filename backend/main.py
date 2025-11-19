import os
import shutil
from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from backend.rag import RAGEngine
from backend.llm import SLMWrapper

app = FastAPI()

# Initialize RAG and LLM
# Ensure model path matches download_model.py
MODEL_PATH = "./models/Phi-3-mini-4k-instruct-q4.gguf"
rag = RAGEngine()

# Lazy load LLM to avoid startup delay if model missing
llm = None

def get_llm():
    global llm
    if llm is None:
        if not os.path.exists(MODEL_PATH):
            raise HTTPException(status_code=500, detail="Model not found. Please run download_model.py")
        llm = SLMWrapper(MODEL_PATH)
    return llm

class ChatRequest(BaseModel):
    message: str

from typing import List

@app.post("/ingest")
async def ingest_documents(files: List[UploadFile] = File(...)):
    total_chunks = 0
    processed_files = []
    
    for file in files:
        temp_file = f"temp_{file.filename}"
        with open(temp_file, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        try:
            num_chunks = rag.ingest_file(temp_file)
            total_chunks += num_chunks
            processed_files.append(file.filename)
            os.remove(temp_file)
        except Exception as e:
            if os.path.exists(temp_file):
                os.remove(temp_file)
            # Continue processing other files or raise? 
            # For now, let's log and continue or maybe return partial success.
            # But to keep it simple, we'll raise for now as per original logic, 
            # or better, just print error and continue to be robust.
            print(f"Error processing {file.filename}: {e}")
            
    return {"filenames": processed_files, "chunks_added": total_chunks}

@app.post("/chat")
async def chat(request: ChatRequest):
    model = get_llm()
    
    # Retrieve context
    context_docs = rag.search(request.message)
    context_text = "\n\n".join(context_docs)
    
    # Format prompt
    system_prompt = "You are a helpful assistant. Answer the user's question based on the provided context."
    full_prompt = model.format_prompt(system_prompt, request.message, context_text)
    
    # Generate response
    response = model.generate(full_prompt)
    
    return {"response": response, "context": context_docs}
