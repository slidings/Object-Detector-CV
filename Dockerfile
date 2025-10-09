# 1. Base Image
FROM ultralytics/ultralytics:latest

# 2. Set Working Directory
WORKDIR /app

# 3. Install System Dependencies for GUI
# ADDED libgtk2.0-dev, which is required for OpenCV's window functions
RUN apt-get update && apt-get install -y libgl1-mesa-glx libgtk2.0-dev

# 4. NEW STEP: Reinstall OpenCV
# This uninstalls the default headless version and installs the full
# version that includes support for GUI functions like cv2.namedWindow
RUN pip install --no-cache-dir opencv-python

# 5. Copy Your Project
COPY . .

# 6. Set the Command to Run (using your script's name)
CMD ["python", "predict_video.py"]
