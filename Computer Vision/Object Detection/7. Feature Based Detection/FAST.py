import cv2

# Load image
img = cv2.imread("../../images/paint/roller_with_rust - Copy.png")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Create FAST detector
fast = cv2.FastFeatureDetector_create()

# Detect keypoints
keypoints = fast.detect(gray, None)

# Draw keypoints
output = cv2.drawKeypoints(img, keypoints, None, (0,255,0))

print("Number of keypoints:", len(keypoints))

cv2.imshow("FAST Keypoints", output)
cv2.waitKey(0)
cv2.destroyAllWindows()