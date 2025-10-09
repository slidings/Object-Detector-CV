FROM python:3.12-slim

# Set the working directory inside the container
# Creates a dir called app in the container and set it as 
# default location for all subsequent commands
WORKDIR /app

# Copy the requirements file into /app dir (for efficient Docker caching)
COPY requirements.txt .

# Install dependencies, including ultralytics and opencv-python
# no-cache-dir option is used to reduce image size
RUN pip install --no-cache-dir -r requirements.txt

# Create the necessary directory structure inside the container
RUN mkdir -p /app/runs/detect/train2/weights

# Copies main prediction script into working dir
COPY predict_webcam.py /app/predict_webcam.py

# Copies the best weight file from local machine to /app dir in container
COPY runs/detect/train/weights/best.pt /app/runs/detect/train2/weights/best.pt

# COMMAND TO RUN THE PREDICTION SCRIPT
# NOTE: The command below requires a webcam attached to the host machine.
# We will use the 'exec' form of CMD
CMD ["python", "predict_webcam.py"]