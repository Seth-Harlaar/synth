from PIL import Image
from enum import Enum
import math
import sys
import time
import random


# class definitions
class Color(Enum):
    pink = [247, 44, 168]
    yellow = [255, 205, 81]
    blue = [20, 82, 210]
    purple = [63, 11, 62]


# quadratic funciton that determines the probability of the scale value
# producing a certain color
def calcProb(scale, b, c):
    a = -0.048828125
    value = a*(scale ** 2) + b*scale + c
    return max(0, value)
        
COLOR_PARAMS = {
    "pink":   (3.125, 50),
    "yellow": (9.375, -350),
    "blue":   (15.625, -1150),
    "purple": (21.875, -2350),
}

max_print = 10
count = 0

def pick_color(scale):
    global count
    # compute base probabilities
    probs = {color: calcProb(scale, b, c) for color, (b, c) in COLOR_PARAMS.items()}

    if(count < max_print):
        print(scale)
        print(probs)

    # generate 4 random multipliers and apply them
    multipliers = {color: random.random() for color in probs}
    
    if(count < max_print):
        print(multipliers)
    adjusted_probs = {color: probs[color] * multipliers[color] for color in probs}

    if(count < max_print):
        print(adjusted_probs)

    # normalize to sum to 1
    total = sum(adjusted_probs.values())
    if total == 0:
        return random.choice(list(probs.keys()))  # fallback
    normalized = {color: p / total for color, p in adjusted_probs.items()}

    if(count < max_print):
        print(normalized)
    
    count += 1

    # weighted pick
    r = random.random()
    cumulative = 0
    for color, p in normalized.items():
        cumulative += p
        if(count < max_print):
            print(r, p, cumulative)
        if r < cumulative:
            return Color[color].value
    
    return 'yellow'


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
        new_pic.putpixel((row, col), tuple(pick_color(scale)))

# === Create unique filename using epoch time ===
timestamp = int(time.time())
output_path = f"synth_{timestamp}.jpg"
new_pic.save(output_path)
print(f"Saved to {output_path}")
