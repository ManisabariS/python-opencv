import numpy as np
from PIL import Image
import os

# Create array
array = np.random.randint(0, 256, (500, 500), dtype=np.uint8)

# Ensure directory exists
os.makedirs("/images/random", exist_ok=True)

# Convert to image and save
img = Image.fromarray(array)
img.save("images/random/random_image.png")

print("Image saved!")