import cv2
import numpy as np

# 🔹 Load images
img = cv2.imread('images/paint/roller_with_rust.png')
template = cv2.imread('images/paint/templates/big rust full.png')

# 🔹 Safety check
if img is None:
    print("Error: Main image not loaded")
    exit()

if template is None:
    print("Error: Template image not loaded")
    exit()

# 🔹 Define ROI on ORIGINAL image (color)
y1, y2 = 130, 400
x1, x2 = 350, 730


roi = img[y1:y2, x1:x2]

# 🔹 Check ROI
if roi.size == 0:
    print("Error: ROI is empty")
    exit()


# 🔹 Convert to grayscale for processing
roi_gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
template_gray = cv2.cvtColor(template, cv2.COLOR_BGR2GRAY)

# 🔹 Edge-based matching
roi_edges = cv2.Canny(roi_gray, 50, 150)
template_edges = cv2.Canny(template_gray, 50, 150)

best_match = None
best_val = -1
best_loc = None

# 🔹 Multi-scale matching
for scale in np.linspace(0.5, 1.5, 20):
    resized_template = cv2.resize(template_edges, None, fx=scale, fy=scale)

    h, w = resized_template.shape[:2]

    # Skip if template larger than ROI
    if h > roi_edges.shape[0] or w > roi_edges.shape[1]:
        continue

    result = cv2.matchTemplate(roi_edges, resized_template, cv2.TM_CCOEFF_NORMED)

    # 🔹 Multiple object detection
    threshold = 0.5
    loc = np.where(result >= threshold)

    for pt in zip(*loc[::-1]):
        # Draw on ROI (color)
        cv2.rectangle(roi,
                      pt,
                      (pt[0] + w, pt[1] + h),
                      (0, 255, 0), 2)

    # 🔹 Best match tracking
    min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)

    if max_val > best_val:
        best_val = max_val
        best_loc = max_loc
        best_match = resized_template

# 🔹 Draw best match (blue box)
if best_loc is not None and best_match is not None:
    h, w = best_match.shape[:2]
    top_left = best_loc
    bottom_right = (top_left[0] + w, top_left[1] + h)

    cv2.rectangle(roi, top_left, bottom_right, (255, 0, 0), 3)

# 🔹 Put ROI back into original image
img[y1:y2, x1:x2] = roi

# 🔹 Show result
cv2.imshow("Detected Objects", img)
cv2.waitKey(0)
cv2.destroyAllWindows()