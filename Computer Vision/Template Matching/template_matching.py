import cv2

img = cv2.imread("images/paint/roller_with_rust.png", 0)
template = cv2.imread("images/paint/templates/New folder/rust.png", 0)

result = cv2.matchTemplate(img, template, cv2.TM_CCOEFF_NORMED)

# Get best match location
min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)

h, w = template.shape
top_left = max_loc
bottom_right = (top_left[0] + w, top_left[1] + h)

cv2.rectangle(img, top_left, bottom_right, 255, 2)

cv2.imshow("Match", img)
cv2.waitKey(0)