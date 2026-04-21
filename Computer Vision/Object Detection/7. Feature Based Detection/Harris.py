import cv2
import numpy as np

# Load image
img = cv2.imread("../../images/paint/roller_with_rust - Copy.png")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Convert to float (IMPORTANT)
gray = np.float32(gray)

# Harris corner detection
dst = cv2.cornerHarris(gray,
                       blockSize=2,
                       ksize=3,
                       k=0.04)

# Dilate for better visibility
dst = cv2.dilate(dst, None)

# Mark corners
img[dst > 0.01 * dst.max()] = [0, 0, 255]

cv2.imshow("Harris Corners", img)
cv2.waitKey(0)
cv2.destroyAllWindows()