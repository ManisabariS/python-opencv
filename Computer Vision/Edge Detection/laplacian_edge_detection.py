import cv2

img = cv2.imread("images/bf.bmp", 0)

# Step 1: Blur (very important)
blur = cv2.GaussianBlur(img, (3,3), 0)

# Step 2: Laplacian
lap = cv2.Laplacian(blur, cv2.CV_64F)

# Step 3: Convert
lap = cv2.convertScaleAbs(lap)
cv2.imshow("Edges", lap)

cv2.waitKey(0)