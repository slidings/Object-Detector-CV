# Testing phase, run inference on webcam video stream and display results with bounding boxes + labels
from ultralytics import YOLO
import cv2

# Load your trained YOLOv8 model
model = YOLO("runs/detect/train/weights/best.pt")  # your trained weights

print("Starting webcam...")
# Open default webcam
cap = cv2.VideoCapture(0)
print("Webcam started.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Run YOLO inference on the frame
    results = model(frame)

    # Draw bounding boxes + labels on the frame
    annotated_frame = results[0].plot()  # returns frame with boxes

    # Show the frame
    cv2.imshow("YOLOv8 Webcam Detection", annotated_frame)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
