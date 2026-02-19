import os
from tkinter import Label

import numpy as np
from PIL import Image
from tkinterdnd2 import DND_FILES, TkinterDnD

def strip_metadata(input_path):
    try:
        # Define your target directory
        output_folder = "/home/austin/Desktop/cleaned_photos" # Adjust for your user
        
        # Create the folder if it doesn't exist
        if not os.path.exists(output_folder):
            os.makedirs(output_folder)

        # Get the filename and join it with the new path
        file_name = os.path.basename(input_path)
        base, _ = os.path.splitext(file_name)
        output_path = os.path.join(output_folder, f"{base}_clean.jpg")

        # 1. Process: Convert to raw array (effectively stripping metadata)
        img = Image.open(input_path).convert('RGB')
        pixel_data = np.array(img)

        # 2. Reconstruct: Save as a fresh image
        new_img = Image.fromarray(pixel_data)
        new_img.save(output_path, "JPEG", quality=100)
        
        return f"Success: {os.path.basename(output_path)}"
    except (IOError, OSError, ValueError) as e:
        return f"Error processing {os.path.basename(input_path)}: {e}"

def handle_drop(event):
    # event.data contains the list of files dropped
    files = root.tk.splitlist(event.data)
    for file_path in files:
        result = strip_metadata(file_path)
        label.config(text=result)

# --- GUI Setup ---
root = TkinterDnD.Tk()
root.title("Image Cleaner")
root.geometry("400x200")

label = Label(root, text="Drag and Drop JPGs here to clean them", 
              padx=20, pady=40, wraplength=350)
label.pack(expand=True, fill='both')

# Register the window as a drop target
root.drop_target_register(DND_FILES)
root.dnd_bind('<<Drop>>', handle_drop)

root.mainloop()