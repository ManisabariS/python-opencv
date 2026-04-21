import cv2
import numpy as np

# Load image
image = cv2.imread("images/bf.bmp")

# ---------------------------
# 1. Blur
kernel_blur = np.ones((3,3), np.float32) / 9
blur = cv2.filter2D(image, -1, kernel_blur)

# ---------------------------
# 2. Sharpen
kernel_sharpen = np.array([
    [0, -1, 0],
    [-1, 5,-1],
    [0, -1, 0]
])
sharpen = cv2.filter2D(image, -1, kernel_sharpen)

# ---------------------------
# 3. Edge Detection
kernel_edge = np.array([
    [-1,-1,-1],
    [-1, 8,-1],
    [-1,-1,-1]
])
edge = cv2.filter2D(image, -1, kernel_edge)

# ---------------------------
# 4. Vertical Edge
kernel_vertical = np.array([
    [-1,0,1],
    [-1,0,1],
    [-1,0,1]
])
vertical = cv2.filter2D(image, -1, kernel_vertical)

# ---------------------------
# 5. Horizontal Edge
kernel_horizontal = np.array([
    [-1,-1,-1],
    [ 0, 0, 0],
    [ 1, 1, 1]
])
horizontal = cv2.filter2D(image, -1, kernel_horizontal)

# ---------------------------
# 6. Emboss
kernel_emboss = np.array([
    [-2,-1,0],
    [-1, 1,1],
    [ 0, 1,2]
])
emboss = cv2.filter2D(image, -1, kernel_emboss)

# ---------------------------
# 7. Gaussian Blur
kernel_gaussian = np.array([
    [1,2,1],
    [2,4,2],
    [1,2,1]
]) / 16
gaussian = cv2.filter2D(image, -1, kernel_gaussian)

# ---------------------------
# Show results
cv2.imshow("Original", image)
cv2.imshow("Blur", blur)
cv2.imshow("Sharpen", sharpen)
cv2.imshow("Edge", edge)
cv2.imshow("Vertical", vertical)
cv2.imshow("Horizontal", horizontal)
cv2.imshow("Emboss", emboss)
cv2.imshow("Gaussian Blur", gaussian)

cv2.waitKey(0)
cv2.destroyAllWindows()