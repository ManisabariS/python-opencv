import cv2

# Load images
img1 = cv2.imread("../../images/paint/templates/rust.png", 0)   # template
img2 = cv2.imread("../../images/paint/roller_with_rust - Copy.png", 0)    # bigger image

# Create ORB
orb = cv2.ORB_create()

# Detect keypoints and descriptors
kp1, des1 = orb.detectAndCompute(img1, None)
kp2, des2 = orb.detectAndCompute(img2, None)

# BF Matcher
bf = cv2.BFMatcher(cv2.NORM_HAMMING)

# KNN Matching
matches = bf.knnMatch(des1, des2, k=2)

# Ratio Test
good = []
for m, n in matches:
    if m.distance < 0.75 * n.distance:
        good.append(m)

# Draw matches
result = cv2.drawMatches(img1, kp1, img2, kp2, good[:20], None)

cv2.imshow("Feature Matching", result)
cv2.waitKey(0)