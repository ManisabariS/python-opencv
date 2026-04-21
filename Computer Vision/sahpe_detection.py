import cv2

# Load image
img = cv2.imread("images/paint/circle.png")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Blur to reduce noise
blur = cv2.GaussianBlur(gray, (5, 5), 0)

# Convert to binary
_, thresh = cv2.threshold(blur, 127, 255, cv2.THRESH_BINARY)

# Find contours
contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

for cnt in contours:
    # Ignore small noise
    area = cv2.contourArea(cnt)
    if area < 500:
        continue

    # Approximate shape
    epsilon = 0.02 * cv2.arcLength(cnt, True)
    approx = cv2.approxPolyDP(cnt, epsilon, True)

    # Count corners
    corners = len(approx)

    # Get bounding box (for labeling)
    x, y, w, h = cv2.boundingRect(approx)

    # Detect shape
    if corners == 3:
        shape = "Triangle"

    elif corners == 4:
        aspect_ratio = float(w) / h
        if 0.95 <= aspect_ratio <= 1.05:
            shape = "Square"
        else:
            shape = "Rectangle"

    elif corners == 5:
        shape = "Pentagon"

    else:
        shape = "Circle"

    # Draw contour
    cv2.drawContours(img, [approx], -1, (0, 255, 0), 2)

    # Put label
    cv2.putText(img, shape, (x, y-10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)

# Show result
cv2.imshow("Shape Detection", img)
cv2.waitKey(0)
cv2.destroyAllWindows()