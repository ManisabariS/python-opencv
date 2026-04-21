import cv2
import numpy as np

# Load image
image = cv2.imread("images/paint/rect_shape_only.png")  # replace with your image path
# image = cv2.resize(image, (1000, 1000))
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Step 1: Edge Detection (Canny)
edges = cv2.Canny(gray, 10, 30)

# Step 2: Contour Detection (from edges)
contours, hierarchy = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
area = cv2.contourArea(contours[0])
print("area:",area)
perimeter = cv2.arcLength(contours[0], True)
print("perimeter:",perimeter)
x, y, w, h = cv2.boundingRect(contours[0])
print("x:",x)
print("y:",y)
print("w:",w)
print("h:",h)
# Draw contours on a copy of original image
contour_image = image.copy()
cv2.drawContours(contour_image, contours, -1, (0, 255, 50), 1)

# Show results
cv2.imshow("Original Image", image)
cv2.imshow("Edges (Canny)", edges)
cv2.imshow("Contours", contour_image)

cv2.waitKey(0)
cv2.destroyAllWindows()