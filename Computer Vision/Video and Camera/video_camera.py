import cv2

# Open webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Cannot open camera")
    exit()

while True:
    ret, frame = cap.read()

    if not ret:
        print("Failed to grab frame")
        break

    # Mirror effect (horizontal flip)
    mirrored = cv2.flip(frame, 1)
    gray = cv2.cvtColor(mirrored, cv2.COLOR_BGR2GRAY)
    # Show original and mirrored (optional)
    cv2.imshow("Original", frame)
    cv2.imshow("Mirror", mirrored)
    cv2.imshow("Gray", gray)
    # Press 'q' to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()