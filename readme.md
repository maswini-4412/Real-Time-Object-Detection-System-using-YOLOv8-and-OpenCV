🚀 YOLOv8 Object Detection System
📌 Project Overview

This project implements an Object Detection System using YOLOv8 and OpenCV.
It supports both:

🖼️ Image-based object detection
🎥 Real-time webcam object detection

The system detects multiple objects and displays bounding boxes, labels, and confidence scores.

🎯 Objective
Detect objects in images and live video
Implement real-time object detection
Understand YOLO working and OpenCV integration
🛠️ Technologies Used
Python 🐍
YOLOv8 (Ultralytics)
OpenCV
NumPy
📂 Project Structure
YOLO Project/
│── images/
│── webcam/
│    └── webcam_yolo.py
│── yolo_project.py
│── yolov8n.pt
│── req.txt
│── README.md
⚙️ Installation
pip install ultralytics opencv-python
▶️ How to Run
🖼️ Image Detection
python yolo_project.py
🎥 Webcam Detection
python webcam/webcam_yolo.py
🧪 Code Explanation
🔹 Image Detection
Loads image using OpenCV
YOLO detects objects
Displays output with bounding boxes
🔹 Webcam Detection
Captures frames from webcam
YOLO processes each frame
Displays real-time detection
📊 Output
Bounding boxes around detected objects
Object labels (person, bottle, etc.)
Confidence scores 