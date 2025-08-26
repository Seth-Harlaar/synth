from PIL import Image
from enum import Enum
import math
import sys
import time


# class definitions
class Color(Enum):
  pink = 0
  yellow = 1
  blue = 2
  purple = 3


# calculate tint/shade
def lerp(a, b, t):
    return int(a + (b - a) * t)

def interpolate_color(c1, c2, t):
    return [lerp(c1[i], c2[i], t) for i in range(3)]

def shade(hue):
    colors = [
        [247, 44, 168],   # pink
        [255, 205, 81],   # yellow
        [20, 82, 210],    # blue
        [63, 11, 62],     # purple
    ]
    
    if hue <= 85:
        t = hue / 85
        return interpolate_color(colors[0], colors[1], t)
    elif hue <= 170:
        t = (hue - 85) / 85
        return interpolate_color(colors[1], colors[2], t)
    else:
        t = (hue - 170) / 85
        return interpolate_color(colors[2], colors[3], t)


# === Get image path from command line ===
if len(sys.argv) < 2:
    print("Usage: python script.py <image_path>")
    sys.exit(1)

image_path = sys.argv[1]

# === Load and process image ===
grey_pic = Image.open(image_path).convert('L')
x, y = grey_pic.size
new_pic = Image.new(mode="RGB", size=(x, y))

for row in range(x):
    for col in range(y):
        scale = grey_pic.getpixel((row, col))
        new_pic.putpixel((row, col), tuple(shade(scale)))

# === Create unique filename using epoch time ===
timestamp = int(time.time())
output_path = f"synth_{timestamp}.jpg"
new_pic.save(output_path)
print(f"Saved to {output_path}")
