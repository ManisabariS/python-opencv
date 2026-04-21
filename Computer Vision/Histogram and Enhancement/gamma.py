import cv2
import numpy as np

img = cv2.imread("images/bf.bmp")
img = cv2.resize(img, (600,400))
gamma = 1.5  # change this

# Normalize to 0–1
norm = img / 255.0

# Apply gamma
gamma_corrected = np.power(norm, gamma)

# Scale back to 0–255
output = (gamma_corrected * 255).astype(np.uint8)
cv2.imshow("Original", img)
cv2.imshow("Gamma", output)
cv2.waitKey(0)