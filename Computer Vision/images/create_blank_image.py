import cv2
import numpy as np

blank_image = np.zeros((1080, 1920, 3), dtype=np.uint8)

blank_image [:] = (255,200,255)

cv2.imshow("Blank Image", blank_image)

cv2.waitKey(0)