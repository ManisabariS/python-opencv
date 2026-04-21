## ************* WITHOUT GROUPING OF RECTANGLES****************

# import cv2

# import numpy as np
#
# # Load images
# img = cv2.imread("../../images/paint/roller_with_rust.png", 0)
# template = cv2.imread("../../images/paint/templates/rust.png", 0)
#
# img_color = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
#
# # Threshold for detection
# threshold = 0.5
#
# # Loop over scales
# for scale in np.linspace(0.5, 1.5, 15):
#
#     # Resize template
#     resized_template = cv2.resize(template, None, fx=scale, fy=scale)
#     h, w = resized_template.shape
#
#     # Skip if too large
#     if h > img.shape[0] or w > img.shape[1]:
#         continue
#
#     # Template matching
#     result = cv2.matchTemplate(img, resized_template, cv2.TM_CCOEFF_NORMED)
#
#     # Get all matching locations
#     locations = np.where(result >= threshold)
#
#     # Draw boxes for all matches
#     for pt in zip(*locations[::-1]):
#         top_left = pt
#         bottom_right = (pt[0] + w, pt[1] + h)
#
#         cv2.rectangle(img_color, top_left, bottom_right, (0, 0, 255), 2)
#
# # Show result
# cv2.imshow("Multi-Scale + Multiple Detection", img_color)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

## ************* WITH GROUPING OF RECTANGLES****************
import cv2
import numpy as np

img = cv2.imread("../../images/paint/roller_with_rust.png", 0)
template = cv2.imread("../../images/paint/templates/rust.png", 0)

img_color = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)

h, w = template.shape
threshold = 0.4

# Match
result = cv2.matchTemplate(img, template, cv2.TM_CCOEFF_NORMED)

# Get locations
locations = np.where(result >= threshold)

rectangles = []

# Store rectangles (IMPORTANT: add twice)
for pt in zip(*locations[::-1]):
    rect = [pt[0], pt[1], w, h]
    rectangles.append(rect)
    rectangles.append(rect)  # duplicate for grouping

# Apply grouping
rectangles, weights = cv2.groupRectangles(rectangles, groupThreshold=1, eps=0.5)

# Draw final rectangles
for (x, y, w, h) in rectangles:
    cv2.rectangle(img_color, (x, y), (x+w, y+h), (0,255,0), 2)

cv2.imshow("Grouped Detection", img_color)
cv2.waitKey(0)
cv2.destroyAllWindows()
