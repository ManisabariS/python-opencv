import cv2
import numpy as np

image = cv2.imread("images/bf.bmp")
print(np.min(image))
print(np.max(image))
print(np.mean(image))
print(np.median(image))
print(np.percentile(image,97.5))

print(np.std(image))