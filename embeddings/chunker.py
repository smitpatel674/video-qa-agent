from langchain_text_splitters import RecursiveCharacterTextSplitter

def create_chunks(text):
    """
    Split text into chunks for vector storage.
    Returns list of text chunks.
    """
    if not text or not text.strip():
        print("Warning: Empty text provided to chunker")
        return []
    
    # Remove metadata labels that might create empty chunks
    # But keep the actual content
    clean_text = text.strip()
    
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
        length_function=len,
        separators=["\n\n", "\n", ". ", " ", ""]
    )
    
    try:
        chunks = splitter.split_text(clean_text)
    except Exception as e:
        print(f"Error splitting text: {e}")
        # Fallback: simple split
        chunks = [clean_text[i:i+500] for i in range(0, len(clean_text), 400)]
    
    # Filter out empty chunks and very short chunks (less than 10 chars)
    chunks = [chunk.strip() for chunk in chunks if chunk.strip() and len(chunk.strip()) >= 10]
    
    if not chunks:
        print(f"Warning: All chunks filtered out. Original text length: {len(text)}")
        # Return at least one chunk with the full text if all were filtered
        if text.strip():
            chunks = [text.strip()]
    
    print(f"Debug: Created {len(chunks)} chunks from {len(text)} characters")
    return chunks
