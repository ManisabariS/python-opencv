import cv2
import numpy as np
import os

# ----------------------------
# Load all templates
# ----------------------------
template_paths = [
    "images/templates/input/water_bottle.jpg",
    "images/templates/input/pen.jpg",
    "images/templates/input/headphone.jpg"
]

templates = []

for path in template_paths:
    img = cv2.imread(path, 0)
    if img is None:
        print(f"Failed to load: {path}")
        continue

    label = os.path.basename(path).split(".")[0]
    h, w = img.shape

    templates.append({
        "label": label,
        "image": img,
        "w": w,
        "h": h
    })

# ----------------------------
# Start camera
# ----------------------------
cap = cv2.VideoCapture(1)
threshold = 0.6

while True:
    ret, frame = cap.read()
    if not ret:
        print("Camera error")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    detections = []

    # ----------------------------
    # Loop through templates
    # ----------------------------
    for temp in templates:
        label = temp["label"]
        template = temp["image"]
        w, h = temp["w"], temp["h"]

        result = cv2.matchTemplate(gray, template, cv2.TM_CCOEFF_NORMED)

        locations = np.where(result >= threshold)

        for pt in zip(*locations[::-1]):
            detections.append({
                "rect": [pt[0], pt[1], w, h],
                "label": label
            })

    # ----------------------------
    # Group rectangles per template
    # ----------------------------
    final_detections = []

    for temp in templates:
        label = temp["label"]

        rects = [d["rect"] for d in detections if d["label"] == label]

        # duplicate rectangles (required trick)
        rects = rects + rects

        if len(rects) > 0:
            grouped_rects, weights = cv2.groupRectangles(rects, 1, 0.2)

            for (x, y, w, h) in grouped_rects:
                final_detections.append({
                    "rect": (x, y, w, h),
                    "label": label
                })

    # ----------------------------
    # Draw results
    # ----------------------------
    for det in final_detections:
        x, y, w, h = det["rect"]
        label = det["label"]

        # Bounding box
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        # Text background
        (text_w, text_h), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)

        cv2.rectangle(
            frame,
            (x, y - text_h - 10),
            (x + text_w, y),
            (0, 255, 0),
            -1
        )

        # Text
        cv2.putText(
            frame,
            label,
            (x, y - 5),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 0, 0),
            2
        )

    # ----------------------------
    # Show output
    # ----------------------------
    cv2.imshow("Multi Template Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# ----------------------------
# Cleanup
# ----------------------------
cap.release()
cv2.destroyAllWindows()