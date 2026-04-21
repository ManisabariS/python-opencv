import cv2
import numpy as np
img = cv2.imread("images/bf.bmp")
gamma = 0.5
table = np.array([((i / 255.0) ** gamma) * 255 for i in range(256)]).astype("uint8")

output = cv2.LUT(img, table)
cv2.imshow("input", img)
cv2.imshow("output", output)
cv2.waitKey(0)
cv2.destroyAllWindows()