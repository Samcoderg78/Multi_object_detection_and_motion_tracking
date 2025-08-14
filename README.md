# 🏏 Cricket Video Analysis — Multi-Object Detection & Ball Trajectory Tracking

This project detects key cricket objects (like **ball**, **bat**, **players**, **stumps**, etc.) and tracks the **ball trajectory** until impact (bat/batsman/wickets) in real-time from cricket match videos.

---

## 📌 Objective

* Detect multiple objects from a cricket match video using a trained **YOLOv8** model.
* Visualize bounding boxes and class labels for all detected objects.
* Track the cricket **ball trajectory** until impact.
* Output a processed video with bounding boxes and trajectory overlay.

---

## 🧠 Workflow

### 1. 🎥 Input: Cricket Videos

We were provided with a dataset of **raw cricket videos** showing various perspectives (side view, front view).

### 2. 🖼️ Frame Extraction

Frames were extracted using OpenCV from all videos:

```python
# extract_frames.py
cv2.VideoCapture -> extract 10 frames per second
```

### 3. ✍️ Manual Annotation

Selected frames were **manually annotated** (bounding boxes) using tools like **Roboflow**. Labels include:

* 'Ball', 'Bat', 'Batsman', 'Bowler', 'Fielder', 'Gloves', 'Helmet', 'Non-Strike Batsman', 'Umpire', 'Wicket-Keeper', 'Wickets'

### 4. 🤖 Model Training

A **YOLOv8s** model (`yolov8s.pt`) was fine-tuned using Ultralytics’ YOLO library:

```python

model.train(
    data="data.yaml",  # containing path, class names
    epochs=50,
    imgsz=640,
    optimizer="Adam"
)
```

### 5. 🎯 Prediction and Trajectory Tracking

* Objects are detected on each video frame.
* Ball coordinates are tracked until **impact with bat/batsman/wickets**.
* A **smoothed trajectory line** is drawn.
* Final result saved as annotated video.

```python
# YOLOv8 + OpenCV inference and tracking
from ultralytics import YOLO
cv2.VideoCapture
cv2.line()  # draw trajectory
cv2.rectangle()  # draw boxes
```

---

## 🗂️ Folder Structure

```
├── frames/
├── annotations/
├── best.pt                 # trained model
├── extract_frames.py
├── train_model.py
├── Object Detection.v2i.yolov8
    ├──test
        ├──images
        ├──labels
    ├──train
        ├──images
        ├──labels
    ├──data.yaml
├── README.md
```

---

## ✅ Output

### 📹 Final Video:

* All detected objects labeled and bounded.
* Ball trajectory drawn in **blue**.
* Detection ends upon **impact**.

---

## 📌 Requirements

* Python 3.8+
* Ultralytics YOLOv8 (`pip install ultralytics`)
* OpenCV (`pip install opencv-python`)

---

## 🔥 Sample Snippet: Ball Detection Logic

```python
if name == "ball":
    cx = int((x1 + x2) / 2)
    cy = int((y1 + y2) / 2)
    ball_center = (cx, cy)
    trajectory.append(ball_center)
```

---

## 📍 Future Work

* Apply **Kalman Filter** or **SORT/DeepSORT** for better trajectory handling.
* Handle **partial occlusions** and **motion blur**.
* Generate **heatmaps** for ball impact zones.
* Add **player pose estimation**.

---

## 🏁 Conclusion

This project is a strong foundation for automated **computer vision in cricket**, allowing object detection, and trajectory tracking using modern deep learning tools.

---