import cv2
#
# img = cv2.imread("image.jpg")
#
# # Resize
# resized = cv2.resize(img, (200, 200))
#
# # Crop
# crop = img[:200, :200]
#
# # Rotate
# rotated = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
# print(img.dtype )
# cv2.imshow("Output", rotated)
# cv2.waitKey(0)
import matplotlib.pyplot as plt
import cv2

img = cv2.imread("images/500X500 1.jpg")          # color
# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# resized = cv2.resize(img, (500, 500))
# print(img.shape)   # (height, width, 3)
# print(gray.shape)  # (height, width)
# plt_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
# plt.imshow(plt_img)
# plt.show()
# cv2.imshow("Output", resized)

resized_img = cv2.resize(img,(500,500))
cv2.imwrite("images/500x500/500X500 1.jpg", resized_img)
cv2.imshow("Output", resized_img)
cv2.waitKey(0)
cv2.destroyAllWindows()