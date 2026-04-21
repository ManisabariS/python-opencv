import cv2

img_og = cv2.imread("images/images/random/random_color_image.png")
img = cv2.cvtColor(img_og, cv2.COLOR_BGR2GRAY)

median = cv2.medianBlur(img, 5)
cv2.imshow("original", img_og)
cv2.imshow("Median", median)
cv2.waitKey(0)