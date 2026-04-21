import cv2
import numpy as np

# Load image in grayscale
img = cv2.imread("images/bf.bmp", 0)

# Create kernel
kernel = np.ones((3,3), np.uint8)

# Apply erosion
eroded = cv2.erode(img, kernel, iterations=1)

# Show images
cv2.imshow("Original", img)
cv2.imshow("Eroded", eroded)
cv2.waitKey(0)
cv2.destroyAllWindows()