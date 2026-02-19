import numpy as np
from PIL import Image
import csv
import argparse
import os

def process_image(input_path, output_path):
    if not os.path.exists(input_path):
        print(f"Error: {input_path} not found.")
        return

    # 1. Load Image
    img = Image.open(input_path).convert('RGB')
    width, height = img.size
    pixel_data = np.array(img) 

    print(f"Processing {width}x{height} image into a grid...")

    # 2. Format pixels for the CSV as "R|G|B"
    grid_data = []
    for y in range(height):
        row = []
        for x in range(width):
            r, g, b = pixel_data[y, x]
            row.append(f"{r}|{g}|{b}")
        grid_data.append(row)

    # 3. Write to CSV
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerows(grid_data)

    print(f"Done! Created a grid of {width} columns and {height} rows.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert JPG to a Grid-based CSV.")
    parser.add_argument("input", help="Input .jpg path")
    parser.add_argument("output", help="Output .csv path")
    args = parser.parse_args()
    process_image(args.input, args.output)