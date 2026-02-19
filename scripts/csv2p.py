import numpy as np
from PIL import Image
import csv
import argparse
import os

def csv_to_image(csv_path, output_path):
    if not os.path.exists(csv_path):
        print(f"Error: {csv_path} not found.")
        return

    print(f"Reading CSV grid from {csv_path}...")
    
    rows = []
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        for row in reader:
            pixel_row = []
            for cell in row:
                # Split the "R|G|B" string back into integers
                try:
                    rgb = [int(val) for val in cell.split('|')]
                    pixel_row.append(rgb)
                except ValueError:
                    # Skip empty cells or headers if they exist
                    continue
            if pixel_row:
                rows.append(pixel_row)

    # Convert the nested list into a 3D NumPy array [Height, Width, 3]
    # uint8 is important: it tells Python these are 8-bit color values (0-255)
    pixel_array = np.array(rows, dtype=np.uint8)
    
    height, width = pixel_array.shape[:2]
    print(f"Detected dimensions: {width}x{height}")

    # Create the image and save
    new_img = Image.fromarray(pixel_array)
    new_img.save(output_path, "JPEG", quality=95)
    
    print(f"Success! Metadata-free image saved as {output_path}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert Grid-based CSV back to a JPG.")
    parser.add_argument("input", help="Input .csv path")
    parser.add_argument("output", help="Output .jpg path")
    
    args = parser.parse_args()
    csv_to_image(args.input, args.output)