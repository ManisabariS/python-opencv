import cv2
import numpy as np

# Load your test image
img = cv2.imread("../../images/paint/blob input/blob input multiple shapes.png", cv2.IMREAD_GRAYSCALE)

# Setup parameters
params = cv2.SimpleBlobDetector_Params()

# 🔥 Detect only WHITE blobs
params.filterByColor = True
params.blobColor = 255

# 🔥 Filter by AREA (important for your image)
params.filterByArea = True
params.minArea = 200     # removes small noise dot
params.maxArea = 500000    # allows big circles

# 🔥 Disable unnecessary filters (keep simple)
params.filterByCircularity = False
params.filterByInertia = False
params.filterByConvexity = False

# Create detector
detector = cv2.SimpleBlobDetector_create(params)

# Detect blobs
keypoints = detector.detect(img)

# Draw blobs
output = cv2.drawKeypoints(
    img, keypoints, None,
    (0, 0, 255),
    cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS
)

# Show result
print("Number of blobs detected:", len(keypoints))

cv2.imshow("Input Image", img)
cv2.imshow("Blob Detection Output", output)
cv2.waitKey(0)
cv2.destroyAllWindows()