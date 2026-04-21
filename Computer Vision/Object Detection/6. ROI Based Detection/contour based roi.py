import cv2

img = cv2.imread("../../images/bf.bmp")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Threshold
_, thresh = cv2.threshold(gray, 12, 255, cv2.THRESH_BINARY)

# Find contours
contours, _ = cv2.findContours(thresh,
                               cv2.RETR_EXTERNAL,
                               cv2.CHAIN_APPROX_NONE)

# Get largest contour
largest = max(contours, key=cv2.contourArea)

# Bounding box
x, y, w, h = cv2.boundingRect(largest)

roi = img[y-20:y+h+20, x-20:x+w+20]
cv2.imshow("ROI", roi)
cv2.waitKey(0)