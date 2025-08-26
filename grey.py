from PIL import Image
from enum import Enum
import math
import sys
import time


# === Get image path from command line ===
if len(sys.argv) < 2:
    print("Usage: python script.py <image_path>")
    sys.exit(1)

image_path = sys.argv[1]

# === Load and process image ===
grey_pic = Image.open(image_path).convert('L')

# === Create unique filename using epoch time ===
timestamp = int(time.time())
output_path = f"greyscale_{timestamp}.jpg"
grey_pic.save(output_path)
print(f"Saved to {output_path}")
