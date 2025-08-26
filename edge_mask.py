import cv2
import numpy as np
import argparse
import os

# Argument parser
parser = argparse.ArgumentParser(description='Detect hard vs soft transitions in grayscale image.')
parser.add_argument('image_path', type=str, help='Path to grayscale image')
args = parser.parse_args()

# Load image (ensure it's grayscale)
img = cv2.imread(args.image_path, cv2.IMREAD_GRAYSCALE)
if img is None:
    raise FileNotFoundError(f"Could not read image: {args.image_path}")

# Step 1: Compute gradients
grad_x = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=3)
grad_y = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=3)

# Step 2: Compute gradient magnitude
gradient_magnitude = cv2.magnitude(grad_x, grad_y)

# Step 3: Normalize gradient magnitude for visualization
normalized_grad = cv2.normalize(gradient_magnitude, None, 0, 255, cv2.NORM_MINMAX)
normalized_grad = np.uint8(normalized_grad)

# Step 4: Threshold for hard transitions
_, hard_edges_mask = cv2.threshold(normalized_grad, 50, 255, cv2.THRESH_BINARY)

# Step 5: Invert to get soft transition areas (optional)
soft_edges_mask = cv2.bitwise_not(hard_edges_mask)

# Save results
base_name = os.path.splitext(os.path.basename(args.image_path))[0]
cv2.imwrite(f"{base_name}_gradient.png", normalized_grad)
cv2.imwrite(f"{base_name}_hard_mask.png", hard_edges_mask)
cv2.imwrite(f"{base_name}_soft_mask.png", soft_edges_mask)

print("Gradient map and masks saved.")
