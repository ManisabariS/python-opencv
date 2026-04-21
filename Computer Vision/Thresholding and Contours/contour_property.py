import cv2

# Load image
img = cv2.imread('images/tiles.png')

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Convert to binary (black & white)
_, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

# Find contours
contours, _ = cv2.findContours(
    thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
)

# Loop through each contour
for cnt in contours:

    # 👉 Area = number of pixels inside shape
    area = cv2.contourArea(cnt)

    # 👉 Perimeter = boundary length of shape
    perimeter = cv2.arcLength(cnt, True)

    # Draw only significant objects
    if area > 100:
        cv2.drawContours(img, [cnt], -1, (200, 200, 0), 2)

        # Get center to display text
        x, y, w, h = cv2.boundingRect(cnt)

        cv2.putText(img, f"A:{int(area)}", (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)

        cv2.putText(img, f"P:{int(perimeter)}", (x, y + 15),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)

        print("Area:", area, "Perimeter:", perimeter)

# Show result
cv2.imshow("Contours", img)
cv2.waitKey(0)
cv2.destroyAllWindows()