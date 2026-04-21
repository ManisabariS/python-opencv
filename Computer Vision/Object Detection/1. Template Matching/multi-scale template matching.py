import cv2
import numpy as np

# Load main image (grayscale)
img = cv2.imread("../../images/paint/roller_with_rust.png", 0)

# Load template (grayscale)
template = cv2.imread("../../images/paint/templates/big rust full.png", 0)

# Convert image to color for drawing
img_color = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)

# Store best match
best_val = -1
best_loc = None
best_scale = 1
best_w, best_h = 0, 0

# Loop over different scales
for scale in np.linspace(0.5, 1.5, 20):

    # Resize template
    resized_template = cv2.resize(template, None, fx=scale, fy=scale)

    h, w = resized_template.shape

    # Skip if template is larger than image
    if h > img.shape[0] or w > img.shape[1]:
        continue

    # Apply template matching
    result = cv2.matchTemplate(img, resized_template, cv2.TM_CCOEFF_NORMED)

    # Get best match for this scale
    min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)

    # Update best match overall
    if max_val > best_val:
        best_val = max_val
        best_loc = max_loc
        best_scale = scale
        best_w, best_h = w, h

# Draw best match rectangle
top_left = best_loc
bottom_right = (top_left[0] + best_w, top_left[1] + best_h)

cv2.rectangle(img_color, top_left, bottom_right, (0, 0, 255), 1)

# Show result
print("Best Match Value:", best_val)
print("Best Scale:", best_scale)
print("Best W:",best_w)
print("Best H:",best_h)


cv2.imshow("Multi-Scale Detection", img_color)
cv2.waitKey(0)
cv2.destroyAllWindows()