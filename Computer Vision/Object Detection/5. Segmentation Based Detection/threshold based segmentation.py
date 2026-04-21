import cv2

img = cv2.imread("../../images/bf.bmp")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Threshold
_, thresh = cv2.threshold(gray, 12, 255, cv2.THRESH_BINARY)

# Show segmented image
cv2.imshow("Segmented", thresh)
cv2.waitKey(0)