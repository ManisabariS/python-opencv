import cv2
import numpy as np

# Load main image (grayscale)
img = cv2.imread("../../images/paint/roller_with_rust.png", 0)

# Load template (grayscale)
template = cv2.imread("../../images/paint/templates/big rust top.png", 0)

# Get template size
h, w = template.shape

# Apply template matching
result = cv2.matchTemplate(img, template, cv2.TM_CCOEFF_NORMED)


min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
print("Max threshold: ",max_val, max_loc)

# Set threshold (tune this)
threshold = 0.9

# Find all locations where matching value >= threshold
locations = np.where(result >= threshold)
print(locations[0])
print(locations[1])
top_left, bottom_right = (locations[1][0], locations[0][0])
# Convert image to color for drawing boxes
img_color = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)

# Draw rectangles for all matches
for pt in zip(*locations[::-1]):  # Switch x and y
    top_left = pt
    bottom_right = (pt[0] + w, pt[1] + h)

    cv2.rectangle(img_color, top_left, bottom_right, (50, 50, 200), 1)

# Show result
cv2.imshow("Multiple Object Detection", img_color)
cv2.waitKey(0)
cv2.destroyAllWindows()