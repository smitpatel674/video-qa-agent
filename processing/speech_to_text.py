import whisper
import os

# Load model once at module level
try:
    model = whisper.load_model("base")
except Exception as e:
    print(f"Warning: Could not load Whisper model: {e}")
    model = None

def audio_to_text(audio_path):
    """Convert audio to text using Whisper."""
    if model is None:
        return ""
    
    if not os.path.exists(audio_path):
        print(f"Warning: Audio file not found: {audio_path}")
        return ""
    
    try:
        result = model.transcribe(audio_path)
        text = result.get("text", "").strip()
        if not text:
            print("Warning: Whisper returned empty transcript")
        return text
    except Exception as e:
        print(f"Error transcribing audio: {e}")
        return ""
