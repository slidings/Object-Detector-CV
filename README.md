# 🖼️ YOLOv8 Object Detection

This repository demonstrates how to **train and test YOLOv8** for object detection tasks using the [Ultralytics YOLO](https://github.com/ultralytics/ultralytics) library.  
It covers training on the **COCO128** dataset and running real-time inference via **webcam feed**.

---

## 🚀 Features
- Train YOLOv8 models on COCO128 or a custom dataset.
- Validate trained models and view metrics.
- Run inference on images or a live webcam stream.
- Display bounding boxes and labels on detections.

---
## 🐳 Docker Support

This project includes a `Dockerfile` for easy setup and deployment, but it comes with specific limitations based on the development environment.

### `predict_video.py` (Linux via Docker)
The provided `Dockerfile` is configured exclusively to run the **`predict_video.py`** script. This setup is tested and works on **Linux** systems or WSL.

**1. Build the Docker Image:**
```bash
docker build -t yolo-detect .
```
**2. Run the Docker Container:**
```
docker run --rm -it -v /tmp/.X11-unix:/tmp/.X11-unix -e DISPLAY=$DISPLAY yolo-detect
```


### `predict_webcam.py` (Windows Native)

Accessing a physical webcam from Docker on Windows is complicated due to the Linux VM layer. For live webcam inference, it is recommended to run `predict_webcam.py` **directly in Python on Windows**. Set up a local Python environment (e.g. `venv`) and install the required packages to run the script.
