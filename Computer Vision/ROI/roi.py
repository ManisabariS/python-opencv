import cv2

image = cv2.imread ("images/bf.bmp")
roi_image = image[120:420,0:640]
cv2.imwrite("images/roi/roi_input.bmp", image)
cv2.imwrite("images/roi/roi_output.bmp", roi_image)
cv2.imshow("image",roi_image)
cv2.waitKey(0)
cv2.destroyAllWindows()