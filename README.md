# 🎥 Video RAG Question Answering System

A powerful video question-answering system that extracts information from videos using audio transcription, OCR, and Retrieval-Augmented Generation (RAG) with open-source LLMs.

## ✨ Features

- **Audio Transcription**: Extracts and transcribes audio from videos using OpenAI Whisper
- **OCR Text Extraction**: Extracts visible text from video frames using Tesseract OCR
- **Intelligent Chunking**: Splits content into optimized chunks for better retrieval
- **Vector Search**: Uses FAISS for fast similarity search
- **Open-Source LLM**: Powered by Ollama (supports llama3.2, mistral, phi3, and more)
- **Web Interface**: User-friendly Gradio interface for easy interaction
- **Comprehensive Debugging**: Detailed logging and error handling throughout the pipeline

## 🏗️ Architecture

```
Video Input
    ↓
[Audio Extraction] → [Speech-to-Text] ─┐
                                        ├→ [Text Combination] → [Chunking] → [FAISS Vector Store]
[Frame Extraction] → [OCR Extraction] ─┘
                                              ↓
                                    [Question] → [Retrieval] → [LLM] → [Answer]
```

## 📋 Prerequisites

- Python 3.8 or higher
- Ollama installed and running ([Download Ollama](https://ollama.ai))
- Tesseract OCR installed:
  - **Windows**: Download from [GitHub](https://github.com/UB-Mannheim/tesseract/wiki)
  - **macOS**: `brew install tesseract`
  - **Linux**: `sudo apt-get install tesseract-ocr`

## 🚀 Installation

### 1. Clone or navigate to the project directory

```bash
cd "video qa"
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and setup Ollama

1. Download and install Ollama from [ollama.ai](https://ollama.ai)
2. Pull a language model:

```bash
ollama pull llama3.2
```

Or use other models:
```bash
ollama pull mistral
ollama pull phi3
ollama pull llama3
```

### 5. Verify Tesseract installation

```bash
tesseract --version
```

## ⚙️ Configuration

### Environment Variables (Optional)

Create a `.env` file in the project root or set environment variables:

```bash
# Ollama Configuration
OLLAMA_MODEL=llama3.2          # Default: llama3.2
OLLAMA_BASE_URL=http://localhost:11434  # Default: http://localhost:11434
```

### Default Settings

- **Ollama Model**: `llama3.2`
- **Ollama URL**: `http://localhost:11434`
- **Chunk Size**: 500 characters
- **Chunk Overlap**: 100 characters
- **Frame Extraction Interval**: 3 seconds
- **Retrieval Count**: 4 documents

## 🎯 Usage

### Start the Application

```bash
python app.py
```

The Gradio interface will open in your browser (usually at `http://127.0.0.1:7860`).

### Using the Interface

1. **Upload Video**: Click the video upload area and select your video file
2. **Process Video**: Click "Process Video" button
   - Wait for processing to complete
   - Check the status message for extraction statistics
3. **Ask Questions**: Type your question in the "Ask Question" field and press Enter
4. **View Answers**: The answer will appear in the "Answer" section

### Example Questions

- "What is the main topic of this video?"
- "What are the key points discussed?"
- "Summarize the conclusion"
- "What did the speaker say about [topic]?"

## 📁 Project Structure

```
video qa/
├── app.py                 # Main Gradio application
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── DEBUGGING_GUIDE.md    # Troubleshooting guide
│
├── processing/           # Video processing modules
│   ├── audio_extractor.py      # Extract audio from video
│   ├── video_to_frames.py      # Extract frames from video
│   ├── speech_to_text.py       # Convert audio to text (Whisper)
│   ├── ocr_extractor.py        # Extract text from frames (Tesseract)
│   └── text_combiner.py        # Combine audio and OCR text
│
├── embeddings/           # Text processing and vectorization
│   ├── chunker.py             # Split text into chunks
│   └── vector_store.py         # FAISS vector store operations
│
├── rag/                  # Retrieval and generation
│   ├── retriever.py           # Document retrieval from vector store
│   └── qa.py                  # Question answering with LLM
│
└── data/                 # Generated data (created automatically)
    ├── audio/            # Extracted audio files
    ├── frames/           # Extracted video frames
    └── faiss_index/      # FAISS vector database
```

## 🔧 How It Works

### 1. Video Processing Pipeline

1. **Audio Extraction**: Extracts audio track from video using MoviePy
2. **Frame Extraction**: Extracts frames at 3-second intervals using OpenCV
3. **Speech-to-Text**: Transcribes audio using Whisper (base model)
4. **OCR Extraction**: Extracts visible text from frames using Tesseract
5. **Text Combination**: Merges audio transcript and OCR text
6. **Chunking**: Splits combined text into overlapping chunks
7. **Vectorization**: Creates embeddings and stores in FAISS

### 2. Question Answering Pipeline

1. **Question Input**: User submits a question
2. **Retrieval**: Searches FAISS for relevant document chunks
3. **Context Building**: Combines retrieved chunks into context
4. **LLM Generation**: Sends context and question to Ollama LLM
5. **Answer Return**: Returns generated answer to user

## 🐛 Troubleshooting

### Common Issues

#### "No text extracted from video"
- **Cause**: Video has no audio or visible text
- **Solution**: Use a video with audio narration or on-screen text

#### "Ollama connection error"
- **Cause**: Ollama is not running
- **Solution**: Start Ollama service: `ollama serve` or ensure it's running in the background

#### "Tesseract not found"
- **Cause**: Tesseract OCR not installed or not in PATH
- **Solution**: Install Tesseract and ensure it's accessible from command line

#### "Model not found" (Ollama)
- **Cause**: Model not pulled in Ollama
- **Solution**: Run `ollama pull llama3.2` (or your chosen model)

#### Empty answers or "Not mentioned in video"
- **Cause**: Content not properly extracted or retrieved
- **Solution**: 
  - Check console output for debug messages
  - Verify video processing completed successfully
  - Check status message for extraction statistics
  - Try reprocessing the video

### Debug Mode

The application includes comprehensive debugging. Check the console output for:
- `Debug:` messages showing progress
- `Warning:` messages indicating potential issues
- `Error:` messages showing failures

See `DEBUGGING_GUIDE.md` for detailed troubleshooting steps.

## 🔍 Advanced Configuration

### Changing the Ollama Model

Edit `config.py` or set environment variable:

```python
OLLAMA_MODEL = "mistral"  # or "phi3", "llama3", etc.
```

### Adjusting Chunk Size

Edit `embeddings/chunker.py`:

```python
chunk_size=1000,  # Increase for longer context
chunk_overlap=200,
```

### Changing Frame Extraction Interval

Edit `processing/video_to_frames.py`:

```python
extract_frames(video_path, FRAME_DIR, interval=5)  # Extract every 5 seconds
```

### Modifying Retrieval Count

Edit `rag/retriever.py`:

```python
def retrieve_docs(db, query, k=8):  # Retrieve 8 documents instead of 4
```

## 📦 Dependencies

### Core
- `gradio` - Web interface
- `python-dotenv` - Environment variable management

### Video & Audio Processing
- `moviepy` - Video/audio manipulation
- `opencv-python` - Video frame extraction
- `pillow` - Image processing

### Speech-to-Text
- `openai-whisper` - Audio transcription
- `torch` - PyTorch for Whisper
- `torchaudio` - Audio processing

### OCR
- `pytesseract` - Python wrapper for Tesseract

### NLP & RAG
- `langchain` - LLM framework
- `langchain-ollama` - Ollama integration
- `langchain-huggingface` - Embeddings
- `langchain-text-splitters` - Text chunking
- `tiktoken` - Token counting

### Vector Database
- `faiss-cpu` - Fast similarity search

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is open source and available for personal and commercial use.

## 🙏 Acknowledgments

- [OpenAI Whisper](https://github.com/openai/whisper) for speech recognition
- [Ollama](https://ollama.ai) for open-source LLM hosting
- [LangChain](https://www.langchain.com/) for RAG framework
- [FAISS](https://github.com/facebookresearch/faiss) for vector search
- [Gradio](https://gradio.app/) for the web interface

## 📧 Support

For issues, questions, or contributions, please check the `DEBUGGING_GUIDE.md` file or open an issue.

---

**Made with ❤️ for video content analysis**
#   v i d e o - q a - a g e n t 
 
 #   v i d e o - q a - a g e n t 
 
 
