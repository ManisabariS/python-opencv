import cv2
import numpy as np

image = cv2.imread("images/bf.bmp",0)
reshape = np.reshape(image, (640,480))

cv2.imshow("Output",reshape)
cv2.waitKey(0)
