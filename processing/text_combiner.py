def combine_texts(audio_text, image_text):
    """
    Combine audio transcript and OCR text from frames.
    Adds metadata to help identify the source of information.
    """
    combined = []
    
    # Handle None values
    audio_text = audio_text or ""
    image_text = image_text or ""
    
    if audio_text.strip():
        combined.append(f"[Audio Transcript]:\n{audio_text.strip()}")
    
    if image_text.strip():
        combined.append(f"[Text from Video Frames]:\n{image_text.strip()}")
    
    if not combined:
        print("Warning: Both audio and image text are empty")
        return ""
    
    result = "\n\n".join(combined)
    print(f"Debug: Combined text length: {len(result)} characters")
    return result
