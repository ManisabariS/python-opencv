import numpy as np
import cv2

# Tile size
tile_h, tile_w = 100, 100

# Create colored tiles (BGR format)
red    = np.full((tile_h, tile_w, 3), (0, 0, 255), dtype=np.uint8)
green  = np.full((tile_h, tile_w, 3), (0, 255, 0), dtype=np.uint8)
blue   = np.full((tile_h, tile_w, 3), (255, 0, 0), dtype=np.uint8)
yellow = np.full((tile_h, tile_w, 3), (0, 255, 255), dtype=np.uint8)
white  = np.full((tile_h, tile_w, 3), (255, 255, 255), dtype=np.uint8)
black  = np.full((tile_h, tile_w, 3), (0, 0, 0), dtype=np.uint8)

# Combine tiles row-wise
row1 = np.hstack((red, green, blue))
row2 = np.hstack((yellow, white, black))

# Combine rows column-wise
image = np.vstack((row1, row2))
cv2.imwrite('images/tiles.png', image)
# Show image
cv2.imshow("Color Tiles", image)
cv2.waitKey(0)
cv2.destroyAllWindows()