import cv2

fgbg = cv2.createBackgroundSubtractorMOG2()
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Flip the frame (mirror effect)
    frame = cv2.flip(frame, 1)

    fgmask = fgbg.apply(frame)

    cv2.imshow('Flipped Frame', frame)
    cv2.imshow('Mask', fgmask)

    if cv2.waitKey(30) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()