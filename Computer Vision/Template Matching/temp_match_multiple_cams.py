import cv2
import numpy as np
import threading
import os

# ----------------------------
# Load templates (same for all cameras)
# ----------------------------
template_paths = [
    "images/templates/input/water_bottle.jpg",
    "images/templates/input/headphone.jpg",
    "images/templates/input/pen.jpg"
]

templates = []

for path in template_paths:
    img = cv2.imread(path, 0)
    if img is None:
        continue

    label = os.path.basename(path).split(".")[0]
    h, w = img.shape

    templates.append({
        "label": label,
        "image": img,
        "w": w,
        "h": h
    })

threshold = 0.6


# ----------------------------
# Camera Worker Function
# ----------------------------
def run_camera(cam_index):

    cap = cv2.VideoCapture(cam_index)

    if not cap.isOpened():
        print(f"Camera {cam_index} not working")
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        detections = []

        # Template matching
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

        # Draw detections
        for det in detections:
            x, y, w, h = det["rect"]
            label = det["label"]

            cv2.rectangle(frame, (x, y), (x+w, y+h), (0,255,0), 2)

            cv2.putText(
                frame,
                label,
                (x, y-5),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0,255,0),
                2
            )

        cv2.imshow(f"Camera {cam_index}", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyWindow(f"Camera {cam_index}")


# ----------------------------
# Start multiple cameras
# ----------------------------
camera_indexes = [0, 1]   # change as needed

threads = []

for cam_id in camera_indexes:
    t = threading.Thread(target=run_camera, args=(cam_id,))
    t.start()
    threads.append(t)

# Wait for all threads
for t in threads:
    t.join()

cv2.destroyAllWindows()