import cv2
import numpy as np

# Load image (grayscale)
img = cv2.imread("images/paint/rect_shape_only.png", 0)

# Create kernel
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5,5))

# Apply dilation
dilated = cv2.dilate(img, kernel, iterations=1)

# Show result
cv2.imshow("Original", img)
cv2.imshow("Dilated", dilated)
cv2.waitKey(0)
cv2.destroyAllWindows()