import cv2
import numpy as np

# Load image (grayscale)
img = cv2.imread("../../images/paint/blob input/blob input multiple shapes.png", 0)

# Convert to color (for drawing)
img_color = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)

# 🔥 Step 1: Threshold
_, thresh = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)

# 🔥 Step 2: Connected Components
num_labels, labels, stats, centroids = cv2.connectedComponentsWithStats(thresh)

print("Total blobs (including background):", num_labels)
print("Actual blobs:", num_labels - 1)

# 🔥 Step 3: Loop through each blob
for i in range(1, num_labels):  # skip background (0)

    x = stats[i, cv2.CC_STAT_LEFT]
    y = stats[i, cv2.CC_STAT_TOP]
    w = stats[i, cv2.CC_STAT_WIDTH]
    h = stats[i, cv2.CC_STAT_HEIGHT]
    area = stats[i, cv2.CC_STAT_AREA]

    # 🔥 Filter small noise
    if area > 200:
        # Draw bounding box
        cv2.rectangle(img_color, (x, y), (x + w, y + h), (0, 255, 0), 2)

        # Draw centroid
        cx, cy = int(centroids[i][0]), int(centroids[i][1])
        cv2.circle(img_color, (cx, cy), 5, (0, 0, 255), -1)

        print(f"Blob {i}: Area={area}, Center=({cx},{cy})")

# Show results
cv2.imshow("Threshold", thresh)
cv2.imshow("Detected Blobs", img_color)

cv2.waitKey(0)
cv2.destroyAllWindows()