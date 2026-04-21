import cv2

img = cv2.imread("images/bf.bmp", 0)  # Grayscale

adaptive = cv2.adaptiveThreshold(
    img,
    255,  # max value
    cv2.ADAPTIVE_THRESH_MEAN_C,  # or GAUSSIAN_C
    cv2.THRESH_BINARY,
    11,  # block size
    2    # constant C
)

cv2.imshow("Adaptive", adaptive)
cv2.waitKey(0)