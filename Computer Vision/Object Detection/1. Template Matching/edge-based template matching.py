import cv2
import numpy as np

# Load main image ()
img = cv2.imread("../../images/paint/roller_with_rust.png")

# Load template ()
template = cv2.imread("../../images/paint/templates/big rust top.png")

# Convert to grayscale
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
gray_template = cv2.cvtColor(template, cv2.COLOR_BGR2GRAY)

# Apply edge detection
img_edges = cv2.Canny(gray_img, 50, 150)
template_edges = cv2.Canny(gray_template, 50, 150)

# Get template size
h, w = template_edges.shape

# Template matching on edges
result = cv2.matchTemplate(img_edges, template_edges, cv2.TM_CCOEFF_NORMED)

# Threshold for multiple detection
threshold = 0.8

locations = np.where(result >= threshold)

# Draw results
img_color = img.copy()

for pt in zip(*locations[::-1]):
    top_left = pt
    bottom_right = (pt[0] + w, pt[1] + h)

    cv2.rectangle(img_color, top_left, bottom_right, (0, 255, 0), 2)

# Show results
cv2.imshow("Edges - Image", img_edges)
cv2.imshow("Edges - Template", template_edges)
cv2.imshow("Edge-Based Matching", img_color)

cv2.waitKey(0)
cv2.destroyAllWindows()