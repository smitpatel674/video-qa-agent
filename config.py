import os

# Ollama Configuration
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")  # Default model: llama3.2
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")  # Default Ollama URL

BASE_DIR = "data"
VIDEO_DIR = f"{BASE_DIR}/videos"
AUDIO_DIR = f"{BASE_DIR}/audio"
FRAME_DIR = f"{BASE_DIR}/frames"
FAISS_DIR = f"{BASE_DIR}/faiss_index"

os.makedirs(VIDEO_DIR, exist_ok=True)
os.makedirs(AUDIO_DIR, exist_ok=True)
os.makedirs(FRAME_DIR, exist_ok=True)
os.makedirs(FAISS_DIR, exist_ok=True)
