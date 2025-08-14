import cv2
import os

# Configuration
VIDEOS_DIR = "videos/"
FRAMES_DIR = "frames/"
SAMPLE_RATE = 10  # Extract 10 frames per second

# Create frames directory if it doesn't exist
os.makedirs(FRAMES_DIR, exist_ok=True)

def extract_frames(video_path, output_dir):
    cap = cv2.VideoCapture(video_path)
    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_interval = int(fps / SAMPLE_RATE)
    count = 0
    
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
            
        if count % frame_interval == 0:
            frame_name = f"{output_dir}/frame_{count:04d}.jpg"
            cv2.imwrite(frame_name, frame)
            
        count += 1
    
    cap.release()
    print(f"Extracted {count // frame_interval} frames from {video_path}")

# Process all videos
for category in ["side view bowler", "side view batsman", "front view"]:
    category_dir = os.path.join(VIDEOS_DIR, category)
    output_category_dir = os.path.join(FRAMES_DIR, category)
    os.makedirs(output_category_dir, exist_ok=True)
    
    for video in os.listdir(category_dir):
        video_path = os.path.join(category_dir, video)
        extract_frames(video_path, output_category_dir)

print("Frame extraction complete!")