from ultralytics import YOLO
import cv2

# Path to your trained YOLOv8 weights
model = YOLO("runs/detect/train/weights/best.pt")

# Path to input video file (place your video in the same folder or adjust path)
video_path = "sample_video.mp4"

print(f"Opening video file: {video_path}")
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Error: Could not open video file.")
    exit()

window_name = "YOLOv8 Video Detection"

cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)

while True:
    ret, frame = cap.read()
    if not ret:
        print("End of video stream.")
        break

    # Run YOLO inference on the current frame
    results = model(frame)

    # Draw bounding boxes + labels on the frame
    annotated_frame = results[0].plot()

    # Instructions for quitting
    cv2.putText(annotated_frame, "Press 'q' to quit", (20, 50), 
                cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 220, 0), 3)
    
    # Display the annotated frame
    cv2.imshow("YOLOv8 Video Detection", annotated_frame)

    # Press 'q' to quit early
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Interrupted by user.")
        break

cap.release()
cv2.destroyAllWindows()
print("Video processing completed.")
