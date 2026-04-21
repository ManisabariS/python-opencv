from ultralytics import YOLO
import cv2

# Load pretrained model
model = YOLO("yolov8n.pt")

# Open webcam
cap = cv2.VideoCapture(0)

# Optional: reduce resolution for speed
cap.set(3, 640)  # width
cap.set(4, 480)  # height

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break

    # Run YOLO detection (faster with smaller size)
    results = model(frame, imgsz=320, conf=0.5)

    # Annotate frame
    annotated_frame = results[0].plot()

    # Display
    cv2.imshow("YOLO Webcam", annotated_frame)

    # Exit on 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()