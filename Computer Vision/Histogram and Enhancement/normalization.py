import cv2

img = cv2.imread("images/1000x1000 color image.png")
# print(img)

norm = cv2.normalize(img,None, 0,1,cv2.NORM_MINMAX)
print(norm)
cv2.imshow("Original", img)
cv2.waitKey(0)