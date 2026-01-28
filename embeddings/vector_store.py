from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
import os

embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

def save_to_faiss(chunks, path):
    """Save text chunks to FAISS vector store."""
    if not chunks or len(chunks) == 0:
        raise ValueError("Cannot save empty chunks list to FAISS")
    
    # Validate chunks have content
    valid_chunks = [c for c in chunks if c and c.strip() and len(c.strip()) > 0]
    if not valid_chunks:
        raise ValueError("All chunks are empty or invalid")
    
    print(f"Debug: Saving {len(valid_chunks)} chunks to FAISS")
    
    try:
        db = FAISS.from_texts(valid_chunks, embeddings)
        
        # Ensure directory exists
        os.makedirs(path, exist_ok=True)
        db.save_local(path)
        
        print(f"Debug: FAISS index saved to {path}")
        return db
    except Exception as e:
        print(f"Error saving to FAISS: {e}")
        raise

def load_faiss(path):
    """Load FAISS vector store from disk."""
    if not os.path.exists(path):
        raise FileNotFoundError(f"FAISS index not found at {path}")
    return FAISS.load_local(path, embeddings, allow_dangerous_deserialization=True)
