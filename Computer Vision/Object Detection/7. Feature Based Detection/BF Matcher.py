import cv2

# Load images
img1 = cv2.imread("../../images/paint/templates/big rust full.png", 0)   # template
img2 = cv2.imread("../../images/paint/roller_with_rust - Copy.png", 0)    # bigger image

# ORB
orb = cv2.ORB_create()
kp1, des1 = orb.detectAndCompute(img1, None)
kp2, des2 = orb.detectAndCompute(img2, None)

# BF Matcher
bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)

# Match
matches = bf.match(des1, des2)

# Sort matches
matches = sorted(matches, key=lambda x: x.distance)

# Draw matches
result = cv2.drawMatches(img1, kp1, img2, kp2,
                         matches[:20], None)

cv2.imshow("BF Matches", result)
cv2.waitKey(0)
cv2.destroyAllWindows()