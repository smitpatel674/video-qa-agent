import pytesseract
import cv2
import os

def extract_text_from_frames(frame_dir):
    """Extract text from video frames using OCR."""
    texts = []
    
    if not os.path.exists(frame_dir):
        print(f"Warning: Frame directory not found: {frame_dir}")
        return ""

    # Get all image files
    image_files = [f for f in os.listdir(frame_dir) 
                   if f.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp'))]
    
    if not image_files:
        print(f"Warning: No image files found in {frame_dir}")
        return ""

    for img in sorted(image_files):  # Process in order
        path = os.path.join(frame_dir, img)
        try:
            image = cv2.imread(path)
            if image is None:
                print(f"Warning: Could not read image {img}")
                continue
                
            # Preprocess image for better OCR
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            
            text = pytesseract.image_to_string(gray)
            if text and text.strip():
                texts.append(text.strip())
        except Exception as e:
            print(f"Warning: OCR failed for {img}: {e}")
            continue

    result = " ".join(texts)
    if not result:
        print("Warning: No text extracted from any frames")
    return result
