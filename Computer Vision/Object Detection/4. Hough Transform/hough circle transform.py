import cv2
import numpy as np

# Load image
img = cv2.imread("../../images/paint/blob input/blob_test_image.png")

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 🔥 Step 1: Blur (VERY IMPORTANT)
gray = cv2.GaussianBlur(gray, (9, 9), 2)

# 🔥 Step 2: Detect circles
circles = cv2.HoughCircles(
    gray,
    cv2.HOUGH_GRADIENT,
    dp=1,  # resolution
    minDist=50,  # minimum distance between circles
    param1=100,  # Canny high threshold
    param2=30,  # sensitivity ⭐
    minRadius=10,  # minimum radius
    maxRadius=100  # maximum radius
)

# 🔥 Step 3: Draw circles
if circles is not None:
    circles = np.uint16(np.around(circles))

    for (x, y, r) in circles[0]:
        # Draw outer circle
        cv2.circle(img, (x, y), r, (0, 255, 0), 2)

        # Draw center point
        cv2.circle(img, (x, y), 2, (0, 0, 255), 3)

# Show results
cv2.imshow("Detected Circles", img)
cv2.waitKey(0)
cv2.destroyAllWindows()