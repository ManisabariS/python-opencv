import cv2

img = cv2.imread("images/bf.bmp")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

blur = cv2.GaussianBlur(gray, (5,5), 1.4)

edges = cv2.Canny(blur, 15, 20)

cv2.imshow("Edges", edges)
cv2.waitKey(0)