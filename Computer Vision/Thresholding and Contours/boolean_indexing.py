import cv2
import numpy as np

# 1. Load image
img = cv2.imread('images/bf.bmp')   # replace with your image path

# Check if image loaded
if img is None:
    print("Error: Image not found!")
    exit()

# 2. Create a black mask (same height & width)
mask = np.zeros(img.shape[:2], dtype=np.uint8)

# 3. Define ROI (Region of Interest)
# Format: mask[y1:y2, x1:x2]
mask[120:420, 90:390] = 255

# 4. Apply mask
result = cv2.bitwise_and(img, img, mask=mask)
result = cv2.cvtColor(result, cv2.COLOR_BGR2GRAY)
result[result > 10] = 255

# 5. Show results
cv2.imshow("Original Image", img)
cv2.imshow("Mask", mask)
cv2.imshow("Result (ROI)", result)

# 6. Save output
cv2.imwrite("images/roi_mask/roi_mask_input.bmp", img)
cv2.imwrite("images/roi_mask/roi_mask_output.bmp", result)

# 7. Wait and close
cv2.waitKey(0)
cv2.destroyAllWindows()