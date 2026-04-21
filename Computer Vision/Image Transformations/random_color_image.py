import numpy as np
from PIL import Image
import os

# Create a 500x500 RGB image (3 channels)
array = np.random.randint(0, 256, (500, 500, 3), dtype=np.uint8)

# Ensure directory exists
os.makedirs("images/images/random", exist_ok=True)

# Convert to image and save
img = Image.fromarray(array, 'RGB')
img.save("images/images/random/random_color_image.png")

print("Color image saved!")