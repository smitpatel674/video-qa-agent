import cv2
import os

def extract_frames(video_path, frame_dir, interval=3):
    """Extract frames from video at specified intervals."""
    # Ensure output directory exists
    os.makedirs(frame_dir, exist_ok=True)
    
    # Clean old frames
    try:
        for old_frame in os.listdir(frame_dir):
            if old_frame.startswith('frame_') and old_frame.endswith('.jpg'):
                os.remove(os.path.join(frame_dir, old_frame))
    except:
        pass
    
    if not os.path.exists(video_path):
        print(f"Error: Video file not found: {video_path}")
        return frame_dir
    
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"Error: Could not open video file: {video_path}")
        return frame_dir
    
    fps = cap.get(cv2.CAP_PROP_FPS)
    if fps <= 0:
        fps = 30  # Default FPS if not available
    fps = int(fps)
    
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    print(f"Debug: Video has {total_frames} frames at {fps} FPS")
    
    count = 0
    frame_id = 0
    frames_extracted = 0

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        if count % (fps * interval) == 0:
            frame_path = os.path.join(frame_dir, f"frame_{frame_id}.jpg")
            success = cv2.imwrite(frame_path, frame)
            if success:
                frames_extracted += 1
            else:
                print(f"Warning: Failed to save frame {frame_id}")
            frame_id += 1

        count += 1

    cap.release()
    print(f"Debug: Extracted {frames_extracted} frames to {frame_dir}")
    
    if frames_extracted == 0:
        print("Warning: No frames were extracted from video")
    
    return frame_dir
