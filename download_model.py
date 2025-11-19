import os
from huggingface_hub import hf_hub_download

from backend.config import Config

MODEL_REPO = Config.MODEL_REPO
MODEL_FILENAME = Config.MODEL_FILENAME
MODELS_DIR = Config.MODELS_DIR

def download_model():
    if not os.path.exists(MODELS_DIR):
        os.makedirs(MODELS_DIR)
    
    print(f"Downloading {MODEL_FILENAME} from {MODEL_REPO}...")
    model_path = hf_hub_download(
        repo_id=MODEL_REPO,
        filename=MODEL_FILENAME,
        local_dir=MODELS_DIR,
        local_dir_use_symlinks=False
    )
    print(f"Model downloaded to: {model_path}")

if __name__ == "__main__":
    download_model()
