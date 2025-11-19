import os
from llama_cpp import Llama

class SLMWrapper:
    def __init__(self, model_path: str, n_ctx: int = 4096):
        self.model_path = model_path
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model not found at {model_path}. Please run download_model.py first.")
        
        # Initialize Llama model
        # n_gpu_layers=-1 attempts to offload all layers to Metal/GPU if available
        self.llm = Llama(
            model_path=model_path,
            n_ctx=n_ctx,
            n_gpu_layers=-1, 
            verbose=True
        )

    def generate(self, prompt: str, max_tokens: int = 512, temperature: float = 0.7, stop: list = None):
        output = self.llm(
            prompt,
            max_tokens=max_tokens,
            temperature=temperature,
            stop=stop or ["<|end|>", "<|user|>", "<|assistant|>"],
            echo=False
        )
        return output["choices"][0]["text"]

    def format_prompt(self, system_prompt: str, user_prompt: str, context: str = "") -> str:
        # Phi-3 prompt format
        # <|system|>\n{system}<|end|>\n<|user|>\n{user}<|end|>\n<|assistant|>
        
        full_system = system_prompt
        if context:
            full_system += f"\n\nContext:\n{context}"
            
        formatted = f"<|system|>\n{full_system}<|end|>\n<|user|>\n{user_prompt}<|end|>\n<|assistant|>"
        return formatted
