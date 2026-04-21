import cv2
import numpy as np

# Load image
img = cv2.imread("../../images/paint/hough input/hough input image.png")

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 🔥 Step 1: Edge detection
edges = cv2.Canny(gray, 50, 150)

# 🔥 Step 2: Hough Line Transform (Probabilistic)
lines = cv2.HoughLinesP(
    edges,
    rho=1,                 # distance resolution (pixels)
    theta=np.pi/180,       # angle resolution (radians)
    threshold=100,         # minimum votes
    minLineLength=50,      # ignore small lines
    maxLineGap=10          # connect broken lines
)

# 🔥 Step 3: Draw lines
if lines is not None:
    for line in lines:
        x1, y1, x2, y2 = line[0]
        cv2.line(img, (x1, y1), (x2, y2), (0, 0, 255), 1)

# Show results
cv2.imshow("Edges", edges)
cv2.imshow("Detected Lines", img)

cv2.waitKey(0)
cv2.destroyAllWindows()