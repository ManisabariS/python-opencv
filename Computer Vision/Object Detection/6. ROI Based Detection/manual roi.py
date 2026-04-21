import cv2

img = cv2.imread("../../images/bf.bmp")

# Crop ROI (y1:y2, x1:x2)
roi = img[120:330+90, 90:330+60]

cv2.imshow("Original", img)
cv2.imshow("ROI", roi)

cv2.waitKey(0)
cv2.destroyAllWindows()