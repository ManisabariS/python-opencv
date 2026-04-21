import cv2
import numpy as np

# Load ONE template (for learning)
template = cv2.imread("images/templates/input/water_bottle.jpg", 0)
h, w = template.shape

# Start camera
cap = cv2.VideoCapture(1)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Match template
    result = cv2.matchTemplate(gray, template, cv2.TM_CCOEFF_NORMED)

    # Get best match only
    _, max_val, _, max_loc = cv2.minMaxLoc(result)

    # Draw box if match is good
    if max_val > 0.6:
        top_left = max_loc
        bottom_right = (top_left[0] + w, top_left[1] + h)
        cv2.rectangle(frame, top_left, bottom_right, (0, 255, 0), 2)

    cv2.imshow("Simple Matching", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()