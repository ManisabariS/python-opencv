import cv2
import numpy as np

# Read image
img = cv2.imread('images/heroine_cropped.jpg')
img = cv2.resize(img, (600, 400))

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Threshold (binary inverse + Otsu)
_, thresh = cv2.threshold(gray, 0, 255,
                          cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

# Noise removal (opening)
kernel = np.ones((3, 3), np.uint8)
opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=2)

# Sure background
sure_bg = cv2.dilate(opening, kernel, iterations=3)

# Sure foreground
dist = cv2.distanceTransform(opening, cv2.DIST_L2, 5)
_, sure_fg = cv2.threshold(dist, 0.7 * dist.max(), 255, 0)

# Convert to uint8
sure_fg = np.uint8(sure_fg)

# Unknown region
unknown = cv2.subtract(sure_bg, sure_fg)

# Marker labelling
_, markers = cv2.connectedComponents(sure_fg)

# Add 1 to all labels so background is not 0
markers = markers + 1

# Mark unknown regions with 0
markers[unknown == 255] = 0

# Apply watershed
markers = cv2.watershed(img, markers)

# Mark boundaries in red
img[markers == -1] = [0, 0, 255]

# Show result
cv2.imshow('Watershed Result', img)
cv2.waitKey(0)
cv2.destroyAllWindows()