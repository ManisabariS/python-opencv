import cv2
import numpy as np

# Read image in grayscale
img = cv2.imread("images/bf.bmp", cv2.IMREAD_GRAYSCALE)
img = img[120:420,90:390]
img[img < 15] = 0
# Check if image loaded
if img is None:
    print("Error: Image not found!")
    exit()

# Sobel Kernels
Kx = np.array([[-1, 0, 1],
               [-2, 0, 2],
               [-1, 0, 1]])

Ky = np.array([[-1, -2, -1],
               [ 0,  0,  0],
               [ 1,  2,  1]])

h, w = img.shape

# Output image (float for precision)
output = np.zeros((h, w), dtype=np.float32)

# Convolution
for i in range(1, h - 1):
    for j in range(1, w - 1):

        # Step 1: Take 3x3 region
        region = img[i-1:i+2, j-1:j+2]

        # Step 2: Multiply with kernels
        gx = np.sum(region * Kx)
        gy = np.sum(region * Ky)

        # Step 3: Combine gradients
        magnitude = np.sqrt(gx**2 + gy**2)

        # Store result
        output[i, j] = magnitude

# Normalize to 0–255
output = cv2.normalize(output, None, 0, 255, cv2.NORM_MINMAX)

# Convert to uint8
output = np.uint8(output)

# Show result
cv2.imshow("Original", img)
cv2.imshow("Sobel Edge Detection", output)
cv2.waitKey(0)
cv2.destroyAllWindows()