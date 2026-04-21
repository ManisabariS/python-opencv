import cv2

img_og = cv2.imread('images/500X500 2.jpg')
img_resized = cv2.resize(img_og, (500, 500))
img = cv2.resize(img_og, (500, 500))
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

edges = cv2.Canny(gray, 150, 200)

contours, _ = cv2.findContours(
    edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
)

cv2.drawContours(img, contours, -1, (0,255,0), 2)

cv2.imshow("Edges", img_resized)
cv2.imshow("Contours", img)
cv2.waitKey(0)
cv2.destroyAllWindows()