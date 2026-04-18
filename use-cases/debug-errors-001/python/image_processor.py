# image_processor.py
import numpy as np
from PIL import Image
import os

def load_and_process(image_path):
    # Load the image and convert it into a compact float32 RGB array.
    with Image.open(image_path) as img:
        processed = img.convert("RGB")
        processed.thumbnail((1024, 1024))
        return np.asarray(processed, dtype=np.float32) / 255.0

def process_images(image_files):
    all_image_data = []

    for image_file in image_files:
        all_image_data.append(load_and_process(image_file))

    return all_image_data

def main():
    # Get list of image files
    image_directory = "sample_images"
    image_files = [os.path.join(image_directory, f) for f in os.listdir(image_directory) if f.endswith('.jpg')]

    # Process all images at once - memory intensive
    processed_data = process_images(image_files)

    # Save or display results...
    print(f"Processed {len(processed_data)} images")

if __name__ == "__main__":
    main()
