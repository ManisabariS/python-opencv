import cv2

img = cv2.imread("images/bf.bmp")
bright = img[:,:,2]
increased = img -50


cv2.imshow("Original", img)
cv2.imshow("Bright", bright)
cv2.imshow("Increased", increased)
cv2.waitKey(0)
cv2.destroyAllWindows()