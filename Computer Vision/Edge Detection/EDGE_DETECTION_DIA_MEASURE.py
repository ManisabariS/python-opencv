import cv2
import numpy as np
import math

# Read image (grayscale)
img = cv2.imread("images/bf.bmp", 0)

# Step 1: Blur (reduces noise)
img_blur = cv2.GaussianBlur(img, (5, 5), 0)



# Step 2: Otsu Threshold (better than adaptive here)
_, thresh = cv2.threshold(
    img_blur, 0, 255,
    cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
)
# cv2.imshow("Thresh", thresh)
# Step 3: Morphology (clean noise)
kernel = np.ones((3, 3), np.uint8)
thresh = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel, iterations=2)

# Step 4: Find contours
contours, hierarchy = cv2.findContours(
    thresh, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE
)

# Sort contours by area
contours = sorted(contours, key=cv2.contourArea, reverse=True)

# Outer and inner contours
outer_contour = contours[0]
inner_contour = contours[1] if len(contours) > 1 else None

# Step 5: Diameter calculation (better method using area)
def get_diameter(contour):
    area = cv2.contourArea(contour)
    diameter = math.sqrt(4 * area / math.pi)  # equivalent circle
    (x, y), radius = cv2.minEnclosingCircle(contour)
    return diameter, (int(x), int(y)), int(radius)

# Outer
outer_diameter, outer_center, outer_radius = get_diameter(outer_contour)

# Inner
if inner_contour is not None:
    inner_diameter, inner_center, inner_radius = get_diameter(inner_contour)
else:
    inner_diameter = 0

# Print results
print("Outer Diameter (pixels):", outer_diameter)
print("Inner Diameter (pixels):", inner_diameter)

# Step 6: Visualization
output = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)

# Draw outer (green)
cv2.circle(output, outer_center, outer_radius, (0, 255, 0), 2)

# Draw inner (red)
if inner_contour is not None:
    cv2.circle(output, inner_center, inner_radius, (0, 0, 255), 2)

# Show results
cv2.imshow("Threshold", thresh)
cv2.imshow("Measured Diameters", output)
cv2.waitKey(0)
cv2.destroyAllWindows()