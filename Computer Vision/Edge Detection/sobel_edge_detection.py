import cv2
import numpy as np

img = cv2.imread("images/bf.bmp", 0)  # grayscale

# Sobel X
sobelx = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=3)

# Sobel Y
sobely = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=3)

# Magnitude
magnitude = np.sqrt(sobelx**2 + sobely**2)

cv2.imshow("Sobel X", sobelx)
cv2.imshow("Sobel Y", sobely)
cv2.imshow("Magnitude", magnitude)
cv2.waitKey(0)