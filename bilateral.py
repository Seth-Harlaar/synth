import cv2
import argparse
import os
import time

# Argument parser setup
parser = argparse.ArgumentParser(description='Apply bilateral filter to an image.')
parser.add_argument('image_path', type=str, help='Path to the input image.')
args = parser.parse_args()

# Load the image
image = cv2.imread(args.image_path)
if image is None:
    raise FileNotFoundError(f"Could not read image at path: {args.image_path}")

# Apply bilateral filter
filtered = cv2.bilateralFilter(image, d=9, sigmaColor=75, sigmaSpace=75)

# Generate output path with epoch timestamp
base_name = os.path.basename(args.image_path)
name, ext = os.path.splitext(base_name)
epoch = int(time.time())
output_name = f"{name}_{epoch}{ext}"
output_path = os.path.join(os.path.dirname(args.image_path), output_name)

# Save filtered image
cv2.imwrite(output_path, filtered)

print(f"Filtered image saved to: {output_path}")
