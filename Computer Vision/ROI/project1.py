# ============================================
# INDUSTRIAL DEFECT DETECTION USING OPENCV
# ============================================

import cv2
import numpy as np

# --------------------------------------------
# STEP 1: READ IMAGE
# --------------------------------------------
# Read the product image (input)
img = cv2.imread("images/paint/Metallic surface with defects and debris.png")

# Check if image is loaded
if img is None:
    print("Error: Image not found!")
    exit()

# --------------------------------------------
# STEP 2: RESIZE IMAGE
# --------------------------------------------
# Resize for consistent processing (important for real-time systems)
img = cv2.resize(img, (600, 400))

# Create a copy for drawing results
output = img.copy()

# --------------------------------------------
# STEP 3: CONVERT TO GRAYSCALE
# --------------------------------------------
# Reduce complexity (color not needed for defect detection)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# --------------------------------------------
# STEP 4: NOISE REMOVAL (GAUSSIAN BLUR)
# --------------------------------------------
# Smooth the image to remove small noise
blur = cv2.GaussianBlur(gray, (5, 5), 0)

# --------------------------------------------
# STEP 5: THRESHOLDING (SEGMENTATION)
# --------------------------------------------
# Convert image to binary (defect vs background)
# THRESH_BINARY_INV -> defects appear white
_, thresh = cv2.threshold(blur, 120, 255, cv2.THRESH_BINARY_INV)

# --------------------------------------------
# STEP 6: MORPHOLOGICAL OPERATIONS
# --------------------------------------------
# Create kernel (structuring element)
kernel = np.ones((3, 3), np.uint8)

# Opening = Erosion + Dilation (remove small noise)
opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=2)

# Closing = Dilation + Erosion (fill small holes)
closing = cv2.morphologyEx(opening, cv2.MORPH_CLOSE, kernel, iterations=2)

# --------------------------------------------
# STEP 7: EDGE DETECTION (OPTIONAL)
# --------------------------------------------
# Detect edges of defects (useful for visualization)
edges = cv2.Canny(closing, 50, 150)

# --------------------------------------------
# STEP 8: FIND CONTOURS
# --------------------------------------------
# Detect all object boundaries (defects)
contours, _ = cv2.findContours(closing, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

# --------------------------------------------
# STEP 9: FILTER & DETECT DEFECTS
# --------------------------------------------
for cnt in contours:

    # Calculate contour area
    area = cv2.contourArea(cnt)

    # Ignore very small areas (noise filtering)
    if area > 200:
        # Get bounding box around defect
        x, y, w, h = cv2.boundingRect(cnt)

        # Draw rectangle around defect
        cv2.rectangle(output, (x, y), (x + w, y + h), (0, 0, 255), 2)

        # Draw contour (optional)
        cv2.drawContours(output, [cnt], -1, (0, 255, 0), 1)

        # Display defect area
        cv2.putText(output, f"Area: {int(area)}", (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)

# --------------------------------------------
# STEP 10: DISPLAY RESULTS
# --------------------------------------------
cv2.imshow("Original Image", img)
cv2.imshow("Grayscale", gray)
cv2.imshow("Threshold", thresh)
cv2.imshow("Morphology (Cleaned)", closing)
cv2.imshow("Edges", edges)
cv2.imshow("Detected Defects", output)

cv2.waitKey(0)
cv2.destroyAllWindows()