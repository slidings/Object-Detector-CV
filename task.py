# Training phase of YOLOv8 on COCO128 dataset
from ultralytics import YOLO

# Load pretrained YOLOv8 model
model = YOLO("yolov8n.pt")  # 'n' = nano (fast), 's' = small, 'm' = medium, 'l' = large

# 1. Train on COCO or custom dataset
# Dataset YAML format: train/val paths + class names
model.train(data="coco128.yaml", epochs=20, imgsz=640)

# 2. Validate performance
metrics = model.val()
print(metrics)

# 3. Run inference on images
results = model(0)  # detect objects in an image
results.show()              # display with bounding boxes

# 4. Save results
results.save("runs/detect/test")
