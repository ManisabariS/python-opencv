import cv2

# Load image
img = cv2.imread("images/paint/rect_shape_only.png")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Convert to binary
_, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

# Find contours
contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

for cnt in contours:
    # Area
    area = cv2.contourArea(cnt)

    # Perimeter
    perimeter = cv2.arcLength(cnt, True)

    # Bounding box
    x, y, w, h = cv2.boundingRect(cnt)

    # Draw rectangle
    cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 2)

    # Centroid
    M = cv2.moments(cnt)
    if M["m00"] != 0:  # avoid division by zero
        cx = int(M["m10"] / M["m00"])
        cy = int(M["m01"] / M["m00"])
        cv2.rectangle(img, (cx, cy), (cx +50 , cy+50 ), (255, 255, 0), 2)
        cv2.circle(img, (cx, cy), 5, (0, 0, 255), -1)


# Show result
cv2.imshow("Contours", img)
cv2.waitKey(0)
cv2.destroyAllWindows()