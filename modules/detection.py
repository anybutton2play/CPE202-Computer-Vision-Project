import cv2

from ultralytics import YOLO

model = YOLO("yolov8n.pt")  # Load a pretrained YOLOv8n model   

def detect_objects(frame):
    results = model(frame)

    return results[0].plot()