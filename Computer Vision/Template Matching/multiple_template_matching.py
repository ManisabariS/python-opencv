import cv2
import glob
import numpy as np
import os

# --- Load main image ---
img_path = "images/paint/roller_with_rust.png"

if not os.path.exists(img_path):
    print("❌ Image path not found:", img_path)
    exit()

img = cv2.imread(img_path, 0)

if img is None:
    print("❌ Failed to load image")
    exit()

img_color = cv2.cvtColor(img, cv2.COLOR_GRAY2BGR)
print("✅ Image loaded")

# --- Load templates ---
template_paths = glob.glob("images/paint/templates/*.png")

if len(template_paths) == 0:
    print("❌ No templates found")
    exit()

print(f"✅ Found {len(template_paths)} templates")

threshold = 0.6 # lowered for better detection
all_rectangles = []

# --- Template matching ---
for path in template_paths:
    template = cv2.imread(path, 0)

    if template is None:
        print("⚠️ Skipping invalid template:", path)
        continue

    h, w = template.shape

    result = cv2.matchTemplate(img, template, cv2.TM_CCOEFF_NORMED)
    locations = np.where(result >= threshold)

    print(f"{path} → matches:", len(locations[0]))

    for pt in zip(*locations[::-1]):
        rect = [pt[0], pt[1], w, h]
        all_rectangles.append(rect)
        all_rectangles.append(rect)  # required for grouping


# --- Check detections ---
print("Total raw rectangles:", len(all_rectangles))

if len(all_rectangles) == 0:
    print("❌ No matches found. Try lowering threshold or check templates.")

# --- Group rectangles ---
rectangles, _ = cv2.groupRectangles(all_rectangles, 1, 0.5)

print("Final rectangles after grouping:", len(rectangles))

# --- Draw results ---
for (x, y, w, h) in rectangles:
    cv2.rectangle(img_color, (x, y), (x + w, y + h), (0, 255, 0), 2)

# --- Show or save output ---
cv2.imshow("Detected Matches", img_color)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Fallback save (always useful)
cv2.imwrite("output.png", img_color)
print("📁 Output saved as output.png")