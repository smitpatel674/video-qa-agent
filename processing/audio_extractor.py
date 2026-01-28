from moviepy.editor import VideoFileClip
import os

def extract_audio(video_path, audio_path):
    """Extract audio from video file."""
    try:
        video = VideoFileClip(video_path)
        if video.audio is None:
            print("Warning: Video has no audio track")
            return None
        
        # Ensure output directory exists
        os.makedirs(os.path.dirname(audio_path), exist_ok=True)
        
        video.audio.write_audiofile(audio_path, verbose=False, logger=None)
        video.close()
        return audio_path
    except Exception as e:
        print(f"Error extracting audio: {e}")
        return None
