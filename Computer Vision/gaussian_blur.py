import cv2

# Read image
img = cv2.imread("images/Image-affected-by-Gaussian-noise.png")

# Apply Gaussian Blur
blur = cv2.GaussianBlur(img, (5, 5), 0)

# Save blurred image
cv2.imwrite("extra images/blurred_image.jpg", blur)

# Optional: display
cv2.imshow("Original", img)
cv2.imshow("Blurred", blur)
cv2.waitKey(0)
cv2.destroyAllWindows()

# import cv2
# import numpy as np
# import matplotlib.pyplot as plt
#
# # Reading the color image
# image = cv2.imread("images/gaussian_noise.png")
#
# # Convert to grayscale
# gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
#
# # Create Gaussian noise with std = 25
# gaussian_noise = 25 * np.random.randn(*gray.shape)
#
# # Display the noise
# plt.figure("Gaussian Noise")
# plt.imshow(gaussian_noise, cmap='gray')
# plt.colorbar()
# plt.show()
#
# # Display the grayscale image
# plt.figure("Grayscale Image")
# plt.imshow(gray, cmap='gray')
# plt.axis('off')
# plt.show()