import cv2
import numpy as np

# Load template
template_path = "images/templates/input/water_bottle.jpg"
template = cv2.imread(template_path, 0)

# Extract label from file name
label = template_path.split("/")[-1].split(".")[0]

h, w = template.shape

# Start camera
cap = cv2.VideoCapture(1)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Template matching
    result = cv2.matchTemplate(gray, template, cv2.TM_CCOEFF_NORMED)

    # Best match
    _, max_val, _, max_loc = cv2.minMaxLoc(result)

    if max_val > 0.6:
        top_left = max_loc
        bottom_right = (top_left[0] + w, top_left[1] + h)

        # Draw bounding box
        cv2.rectangle(frame, top_left, bottom_right, (0, 255, 0), 2)

        # --- Draw label background ---
        (text_w, text_h), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2)

        cv2.rectangle(
            frame,
            (top_left[0], top_left[1] - text_h - 10),
            (top_left[0] + text_w, top_left[1]),
            (0, 255, 0),
            -1
        )

        # --- Put label text ---
        cv2.putText(
            frame,
            label,
            (top_left[0], top_left[1] - 5),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 0, 0),
            2
        )

        # Optional: show confidence
        confidence_text = f"{max_val:.2f}"
        cv2.putText(
            frame,
            confidence_text,
            (top_left[0], bottom_right[1] + 20),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 0),
            2
        )

    cv2.imshow("1. Template Matching with Label", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()