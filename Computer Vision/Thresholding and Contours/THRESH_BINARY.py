import cv2

# Read image (grayscale is recommended)
img = cv2.imread("images/bf.bmp", cv2.IMREAD_GRAYSCALE)
img = cv2.resize(img,(500,500))
# Check if image loaded
if img is None:
    print("Error: Image not found")
    exit()

# Apply threshold
_, th = cv2.threshold(img, 14, 255, cv2.THRESH_BINARY)

# Show images
cv2.imshow("Original", img)
cv2.imshow("Thresholded", th)

# Wait and close
cv2.waitKey(0)
cv2.destroyAllWindows()