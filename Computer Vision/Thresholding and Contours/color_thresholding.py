import cv2
import numpy as np

# Load the image
image = cv2.imread('images/heroine_cropped.jpg')
image = cv2.resize(image,(300,300))
# Convert the image to HSV color space
hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# Define lower and upper HSV boundaries for blue
lower_blue = np.array([10, 50, 50])
upper_blue = np.array([25, 255, 200])
# Create mask
blue_mask = cv2.inRange(hsv_image, lower_blue, upper_blue)

# Extract blue regions
result = cv2.bitwise_and(image, image, mask=blue_mask)

# Display images (FIXED)
cv2.imshow("Original Image", image)
cv2.imshow("Blue Mask", blue_mask)
cv2.imshow("Result", result)

# Wait for key press and close windows (IMPORTANT)
cv2.waitKey(0)
cv2.destroyAllWindows()