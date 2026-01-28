import gradio as gr
import os
from config import *
from processing.audio_extractor import extract_audio
from processing.video_to_frames import extract_frames
from processing.speech_to_text import audio_to_text
from processing.ocr_extractor import extract_text_from_frames
from processing.text_combiner import combine_texts
from embeddings.chunker import create_chunks
from embeddings.vector_store import save_to_faiss, load_faiss
from rag.retriever import retrieve_docs
from rag.qa import answer_question

db = None

def process_video(video):
    global db

    try:
        video_path = video
        audio_path = f"{AUDIO_DIR}/audio.wav"

        # Step 1: Extract audio and frames
        print("Step 1: Extracting audio...")
        audio_result = extract_audio(video_path, audio_path)
        if audio_result is None:
            print("Warning: Audio extraction returned None")
        
        print("Step 2: Extracting frames...")
        extract_frames(video_path, FRAME_DIR)

        # Step 2: Extract text from audio and frames
        print("Step 3: Converting audio to text...")
        audio_text = audio_to_text(audio_path) if audio_result else ""
        print(f"Debug: Audio text length: {len(audio_text) if audio_text else 0} characters")
        
        print("Step 4: Extracting text from frames...")
        image_text = extract_text_from_frames(FRAME_DIR)
        print(f"Debug: Image text length: {len(image_text) if image_text else 0} characters")

        # Step 3: Combine and chunk text
        print("Step 5: Combining texts...")
        full_text = combine_texts(audio_text, image_text)
        
        if not full_text or not full_text.strip():
            return f"""❌ No text extracted from video. 
            
Debug Info:
- Audio text: {len(audio_text) if audio_text else 0} characters
- Image text: {len(image_text) if image_text else 0} characters

Please check:
1. Does the video have audio?
2. Does the video have visible text on screen?
3. Try a different video format."""

        print("Step 6: Creating chunks...")
        chunks = create_chunks(full_text)
        print(f"Debug: Created {len(chunks) if chunks else 0} chunks")
        
        if not chunks or len(chunks) == 0:
            return f"❌ Failed to create text chunks. Full text length: {len(full_text)}"

        # Validate chunks have content
        valid_chunks = [c for c in chunks if c and c.strip()]
        if not valid_chunks:
            return f"❌ All chunks are empty. Full text preview: {full_text[:200]}..."
        
        print(f"Step 7: Saving to vector store ({len(valid_chunks)} valid chunks)...")
        # Save to vector store
        db = save_to_faiss(valid_chunks, FAISS_DIR)

        # Return success message with some stats
        text_length = len(full_text)
        num_chunks = len(valid_chunks)
        preview = full_text[:100].replace('\n', ' ')
        return f"""✅ Video processed successfully!

📊 Statistics:
- Extracted {text_length} characters
- Created {num_chunks} chunks
- Audio text: {len(audio_text) if audio_text else 0} chars
- Image text: {len(image_text) if image_text else 0} chars

📝 Preview: {preview}...

💬 You can now ask questions about the video."""
    
    except Exception as e:
        import traceback
        error_details = traceback.format_exc()
        return f"❌ Error processing video: {str(e)}\n\nDetails:\n{error_details}"

def ask(question):
    if not db:
        return "❌ Upload and process a video first."
    
    if not question or not question.strip():
        return "❌ Please enter a question."

    try:
        print(f"\n=== Processing question: {question} ===")
        docs = retrieve_docs(db, question)
        
        # Debug: Check if docs are retrieved
        if not docs:
            return "❌ No relevant content found. The video might not contain information related to your question, or the video processing may have failed."
        
        # Additional validation: check if docs have content
        valid_docs = []
        for d in docs:
            if hasattr(d, 'page_content'):
                content = d.page_content
                if content and content.strip() and len(content.strip()) > 0:
                    valid_docs.append(d)
                    print(f"Debug: Valid doc - {len(content)} chars: {content[:100]}...")
                else:
                    print(f"Warning: Doc has empty/invalid content")
            else:
                print(f"Warning: Doc missing page_content attribute")
        
        if not valid_docs:
            # Show what was retrieved for debugging
            debug_info = []
            for i, d in enumerate(docs):
                if hasattr(d, 'page_content'):
                    debug_info.append(f"Doc {i+1}: {len(d.page_content)} chars - '{d.page_content[:50]}...'")
                else:
                    debug_info.append(f"Doc {i+1}: No page_content attribute")
            
            return f"""❌ Retrieved documents are empty or invalid.

Debug Info:
{chr(10).join(debug_info)}

The video may not have been processed correctly. Please try processing the video again."""
        
        print(f"Debug: Using {len(valid_docs)} valid documents")
        return answer_question(valid_docs, question)
    except Exception as e:
        import traceback
        error_details = traceback.format_exc()
        return f"❌ Error retrieving answer: {str(e)}\n\nDetails:\n{error_details}"

with gr.Blocks() as demo:
    gr.Markdown("## 🎥 Video RAG Question Answering")

    video = gr.Video()
    status = gr.Textbox()
    btn = gr.Button("Process Video")

    question = gr.Textbox(label="Ask Question")
    answer = gr.Textbox(label="Answer")

    btn.click(process_video, video, status)
    question.submit(ask, question, answer)

demo.launch()
