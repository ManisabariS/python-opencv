import cv2
import numpy as np
image = cv2.imread("images/1000x1000 color image.png")
image = image.flatten()
cv2.imwrite("images/flatten_bf.bmp", image)
cv2.imshow("Original", image)
cv2.waitKey(0)