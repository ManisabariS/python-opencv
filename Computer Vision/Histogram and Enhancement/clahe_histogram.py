import cv2
from PIL import Image
img = cv2.imread('images/bf.bmp', 0)

clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
result = clahe.apply(img)
if result is  None:
    print("No image")
    exit(0)
else:
    #cv2.imwrite('images/images/clahe_histogram/output.png', result)
    result.save('images/images/clahe_histogram/output.png')
    print("Image saved")
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    exit(0)


