import os
from llama_cpp import Llama

from backend.config import Config

class SLMWrapper:
    def __init__(self, model_path: str = None, n_ctx: int = 4096):
        self.model_path = model_path or Config.MODEL_PATH
        if not os.path.exists(self.model_path):
            raise FileNotFoundError(f"Model not found at {self.model_path}. Please run download_model.py first.")
        
        # Initialize Llama model
        self.llm = Llama(
            model_path=self.model_path,
            n_ctx=n_ctx,
            n_gpu_layers=-1, 
            verbose=True
        )

    def generate(self, prompt: str, max_tokens: int = 512, temperature: float = 0.7, stop: list = None):
        output = self.llm(
            prompt,
            max_tokens=max_tokens,
            temperature=temperature,
            stop=stop or ["<|end|>", "<|user|>", "<|assistant|>", "</s>"],
            echo=False
        )
        return output["choices"][0]["text"]

    def format_prompt(self, system_prompt: str, user_prompt: str, context: str = "") -> str:
        template_type = Config.PROMPT_TEMPLATE.lower()
        
        full_system = system_prompt
        if context:
            full_system += f"\n\nContext:\n{context}"

        if template_type == "phi3":
            # <|system|>\n{system}<|end|>\n<|user|>\n{user}<|end|>\n<|assistant|>
            return f"<|system|>\n{full_system}<|end|>\n<|user|>\n{user_prompt}<|end|>\n<|assistant|>"
        
        elif template_type == "chatml":
            # <|im_start|>system\n{system}<|im_end|>\n<|im_start|>user\n{user}<|im_end|>\n<|im_start|>assistant\n
            return f"<|im_start|>system\n{full_system}<|im_end|>\n<|im_start|>user\n{user_prompt}<|im_end|>\n<|im_start|>assistant\n"
            
        elif template_type == "llama2":
            # [INST] <<SYS>>\n{system}\n<</SYS>>\n\n{user} [/INST]
            return f"[INST] <<SYS>>\n{full_system}\n<</SYS>>\n\n{user_prompt} [/INST]"
            
        else:
            # Default/Raw
            return f"System: {full_system}\nUser: {user_prompt}\nAssistant:"
